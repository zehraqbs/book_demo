"""
chatbot_brain.py
================
Handles conversation logic, state machine, AI responses, and product Q&A.

State flow:
    greeting
      → collect_basic_info      (name, then email — lead saved immediately)
      → collect_requirement     (what problem are you solving?)
      → recommend_products      (RAG-matched products shown as buttons in UI)
      → collect_booking_info    (company, then requirement details)
      → time_selection          (handled by UI buttons)
      → confirm_booking         (user confirms details)
      → done                    (booking created)

At any state, product questions are intercepted and answered via RAG.
"""

import re
from groq import Groq
from config import GROQ_API_KEY, SERVICES, CONTACT_STORAGE, CHATBOT_CONFIG
from product_matcher import ProductMatcher
from products import PRODUCTS

# ─────────────────────────────────────────────────────────────────────────────
# CONTACT STORAGE (optional)
# ─────────────────────────────────────────────────────────────────────────────

if CONTACT_STORAGE.get('enabled'):
    try:
        from contact_storage import ContactStorage
    except ImportError:
        print("Warning: contact_storage.py not found")
        ContactStorage = None
else:
    ContactStorage = None


class ChatbotBrain:
    """Handles chatbot conversation logic, AI responses, and product matching."""

    def __init__(self):
        # Groq AI client
        try:
            self.client = Groq(api_key=GROQ_API_KEY)
            self.model = CHATBOT_CONFIG.get('model', 'llama-3.1-8b-instant')
        except Exception as e:
            print(f"Warning: Groq client init failed: {e}")
            self.client = None
            self.model = 'llama-3.1-8b-instant'

        # Product matcher (RAG)
        try:
            self.matcher = ProductMatcher()
        except Exception as e:
            print(f"Warning: ProductMatcher init failed: {e}")
            self.matcher = None

        # Contact storage (Google Sheets)
        if CONTACT_STORAGE.get('enabled') and ContactStorage:
            try:
                self.contact_storage = ContactStorage(
                    spreadsheet_id=CONTACT_STORAGE['spreadsheet_id']
                )
                print("✅ Contact storage initialized")
            except Exception as e:
                print(f"⚠️  Contact storage init failed: {e}")
                self.contact_storage = None
        else:
            self.contact_storage = None

    # ─────────────────────────────────────────────────────────────────────────
    # MAIN ENTRY POINT
    # ─────────────────────────────────────────────────────────────────────────

    def process_message(self, user_message: str, current_state: str, booking_data: dict) -> dict:
        """
        Process user message and return next action.

        Args:
            user_message:  Raw user input
            current_state: Current state in the conversation flow
            booking_data:  Accumulated booking data so far

        Returns:
            dict with keys:
              - message:      Bot response text (or special flag like 'confirm_yes')
              - next_state:   Next state string
              - booking_data: (optional) New fields to merge into booking_data
              - matches:      (optional) List of product match dicts for UI rendering
        """
        user_lower = user_message.lower().strip()

        # ── PRODUCT Q&A INTERCEPT ──────────────────────────────────────────
        # At any state (except mid-booking confirmation), check if the user
        # is asking a product question. If yes, answer it and stay in state.
        if self._should_intercept_for_qa(user_lower, current_state):
            answer = self._answer_product_question(user_message, booking_data)
            return {
                'message': answer,
                'next_state': current_state,  # Stay where we are
            }

        # ── STATE MACHINE ──────────────────────────────────────────────────
        if current_state == 'greeting':
            return self._handle_greeting(user_lower, booking_data)

        elif current_state == 'collect_basic_info':
            return self._handle_basic_info_collection(user_message, booking_data)

        elif current_state == 'collect_requirement':
            return self._handle_requirement_collection(user_message, booking_data)

        elif current_state == 'recommend_products':
            # Product selection is handled by UI buttons.
            # Text input here = product question, already intercepted above.
            return {
                'message': 'Please select a product from the options above, or ask me anything about them.',
                'next_state': 'recommend_products',
            }

        elif current_state == 'service_selection':
            return {
                'message': 'Please select a service from the options above.',
                'next_state': 'service_selection',
            }

        elif current_state == 'collect_booking_info':
            return self._handle_booking_info_collection(user_message, booking_data)

        elif current_state == 'time_selection':
            return {
                'message': 'Please select an available time slot from the options above.',
                'next_state': 'time_selection',
            }

        elif current_state == 'confirm_booking':
            return self._handle_booking_confirmation(user_lower, booking_data)

        else:
            return self._handle_greeting(user_lower, booking_data)

    # ─────────────────────────────────────────────────────────────────────────
    # STATE: GREETING
    # ─────────────────────────────────────────────────────────────────────────

    def _handle_greeting(self, user_message: str, booking_data: dict) -> dict:
        """Handle initial message and route to the right path."""

        booking_keywords = ['book', 'schedule', 'meeting', 'demo', 'consultation', 'appointment']
        service_keywords = ['service', 'offer', 'help', 'what do you do', 'product', 'solution', 'provide']

        if any(kw in user_message for kw in booking_keywords):
            if 'name' in booking_data and 'email' in booking_data:
                # Already know who they are — jump to requirement collection
                return {
                    'message': (
                        f"Great {booking_data['name']}! To recommend the right product for your demo, "
                        f"could you briefly describe what challenge you're looking to solve?"
                    ),
                    'next_state': 'collect_requirement',
                }
            return {
                'message': "I'd love to help you book a demo! First, could I get your name?",
                'next_state': 'collect_basic_info',
                'booking_data': {'interaction_type': 'booking'},
            }

        if any(kw in user_message for kw in service_keywords):
            return {
                'message': (
                    "We build a range of AI-powered and enterprise software products — "
                    "from recruitment automation to field service management, warehouse control, "
                    "computer vision, and more.\n\n"
                    "To point you to exactly the right one, what challenge are you trying to solve? "
                    "But first, may I get your name?"
                ),
                'next_state': 'collect_basic_info',
                'booking_data': {'interaction_type': 'inquiry'},
            }

        # General message — collect contact info while answering
        ai_response = self._get_ai_response(user_message)
        return {
            'message': ai_response + "\n\nBy the way, I can also help you find the right product and book a demo. What's your name?",
            'next_state': 'collect_basic_info',
            'booking_data': {'interaction_type': 'general'},
        }

    # ─────────────────────────────────────────────────────────────────────────
    # STATE: COLLECT BASIC INFO (name → email)
    # ─────────────────────────────────────────────────────────────────────────

    def _handle_basic_info_collection(self, user_message: str, booking_data: dict) -> dict:
        """Collect name then email. Save lead to Google Sheets as soon as email is captured."""

        # Step 1: Get name
        if 'name' not in booking_data:
            name = self._extract_name(user_message)
            if name:
                return {
                    'message': f"Nice to meet you, {name}! What's your email address?",
                    'next_state': 'collect_basic_info',
                    'booking_data': {'name': name},
                }
            return {
                'message': "I didn't catch your name. Could you share your full name?",
                'next_state': 'collect_basic_info',
            }

        # Step 2: Get email and immediately save lead
        if 'email' not in booking_data:
            email = self._extract_email(user_message)
            if email:
                # Save lead immediately — even if they don't book
                self._save_contact({
                    'name': booking_data.get('name'),
                    'email': email,
                    'status': 'Lead',
                    'source': 'Chatbot',
                })

                return {
                    'message': (
                        f"Thanks {booking_data['name']}! To help recommend the right product, "
                        f"could you briefly describe what challenge you're looking to solve? "
                        f"For example: 'we struggle with manual inventory tracking' or "
                        f"'we need better field technician management'."
                    ),
                    'next_state': 'collect_requirement',
                    'booking_data': {'email': email},
                }
            return {
                'message': "Please share a valid email address (e.g. name@company.com).",
                'next_state': 'collect_basic_info',
            }

        return {
            'message': "How can I help you today?",
            'next_state': 'greeting',
        }

    # ─────────────────────────────────────────────────────────────────────────
    # STATE: COLLECT REQUIREMENT (NEW)
    # ─────────────────────────────────────────────────────────────────────────

    def _handle_requirement_collection(self, user_message: str, booking_data: dict) -> dict:
        """
        Collect user's requirement/challenge, then run semantic matching
        and return product recommendations.
        """
        requirement = user_message.strip()

        if len(requirement) < 5:
            return {
                'message': (
                    "Could you describe your challenge in a bit more detail? "
                    "For example: what process is causing pain, or what outcome are you looking for?"
                ),
                'next_state': 'collect_requirement',
            }

        # Run RAG matching
        matches = []
        if self.matcher:
            matches = self.matcher.match_products(requirement, top_n=3)

        # Update contact in sheet with requirement context
        self._save_contact({
            'email': booking_data.get('email'),
            'requirement': requirement,
            'status': 'Qualified',
        })

        if matches:
            formatted = self.matcher.format_matches_for_chat(matches)
            return {
                'message': formatted,
                'next_state': 'recommend_products',
                'booking_data': {'initial_requirement': requirement},
                'matches': matches,  # Passed to app.py for button rendering
            }

        # Fallback: no good match found
        return {
            'message': (
                "Thanks for sharing that! Let me show you all our products so you can pick "
                "the one that sounds most relevant."
            ),
            'next_state': 'recommend_products',
            'booking_data': {'initial_requirement': requirement},
            'matches': [],
        }

    # ─────────────────────────────────────────────────────────────────────────
    # STATE: COLLECT BOOKING INFO (company → requirement detail)
    # ─────────────────────────────────────────────────────────────────────────

    def _handle_booking_info_collection(self, user_message: str, booking_data: dict) -> dict:
        """Collect company name then meeting requirement detail."""

        # Step 1: Company name
        if 'company' not in booking_data:
            company = user_message.strip()
            service_key = booking_data.get('service', '')
            service_name = SERVICES.get(service_key, {}).get('name', 'our product')

            self._save_contact({
                'email': booking_data.get('email'),
                'company': company,
                'service_interest': service_name,
                'status': 'Interested',
            })

            return {
                'message': f"Got it! And what specifically would you like to cover in the {service_name} demo?",
                'next_state': 'collect_booking_info',
                'booking_data': {'company': company},
            }

        # Step 2: Meeting requirement detail → move to time selection
        if 'requirement' not in booking_data:
            requirement = user_message.strip()

            self._save_contact({
                'email': booking_data.get('email'),
                'requirement': requirement,
                'status': 'Ready to Book',
            })

            return {
                'message': "Perfect! Let me pull up the available time slots...",
                'next_state': 'time_selection',
                'booking_data': {'requirement': requirement},
            }

        return {
            'message': "Something went wrong. Let's start over.",
            'next_state': 'greeting',
        }

    # ─────────────────────────────────────────────────────────────────────────
    # STATE: CONFIRM BOOKING
    # ─────────────────────────────────────────────────────────────────────────

    def _handle_booking_confirmation(self, user_message: str, booking_data: dict) -> dict:
        """Handle yes/no confirmation before creating the calendar event."""

        yes_words = ['yes', 'confirm', 'book', 'proceed', 'correct', 'right', 'yep', 'sure', 'ok', 'okay']
        no_words  = ['no', 'cancel', 'change', 'wrong', 'nope', 'edit', 'different']

        if any(w in user_message for w in yes_words):
            return {
                'message': 'confirm_yes',  # Special flag: app.py proceeds with booking
                'next_state': 'confirm_booking',
            }
        if any(w in user_message for w in no_words):
            return {
                'message': "No problem! Let me show the available slots again so you can choose a different time.",
                'next_state': 'time_selection',
            }
        return {
            'message': "Please reply **Yes** to confirm the booking or **No** to choose a different slot.",
            'next_state': 'confirm_booking',
        }

    # ─────────────────────────────────────────────────────────────────────────
    # PRODUCT Q&A — RAG-POWERED
    # ─────────────────────────────────────────────────────────────────────────

    def _should_intercept_for_qa(self, user_message: str, current_state: str) -> bool:
        """
        Decide whether to intercept this message for product Q&A.
        Don't intercept during confirmation state (yes/no answers).
        """
        if current_state == 'confirm_booking':
            return False
        if self.matcher is None:
            return False
        return self.matcher.is_product_question(user_message)

    def _answer_product_question(self, user_message: str, booking_data: dict) -> str:
        """
        Retrieve relevant product context via RAG and answer using Groq.
        Falls back to a general answer if context retrieval fails.
        """
        context = ""
        if self.matcher:
            context = self.matcher.get_qa_context(user_message)

        if context:
            system_prompt = f"""You are a QBS consulting assistant helping a potential client.
Answer the user's question based ONLY on the product information provided below.
Be accurate, concise, and professional. Keep your answer under 150 words.
If the answer is not in the product info provided, say so honestly — do not make things up.

--- PRODUCT INFORMATION ---
{context}
--- END PRODUCT INFORMATION ---"""
        else:
            system_prompt = """You are a QBS consulting assistant.
Answer the user's question about QBS products professionally and concisely.
If you're unsure about specific details, acknowledge that and offer to connect them with the right team.
Keep your answer under 100 words."""

        return self._call_groq(user_message, system_prompt)

    # ─────────────────────────────────────────────────────────────────────────
    # GROQ AI
    # ─────────────────────────────────────────────────────────────────────────

    def _get_ai_response(self, user_message: str) -> str:
        """General AI response for non-product messages."""
        system_prompt = """You are a helpful QBS consulting assistant.
QBS builds enterprise software products: recruitment automation, field service management,
warehouse & supply chain systems, AI computer vision, RPA automation, quality control, 
visitor management, authentication, invoicing, and maintenance management.
Be friendly, professional, and concise. Keep responses under 80 words."""
        return self._call_groq(user_message, system_prompt)

    def _call_groq(self, user_message: str, system_prompt: str) -> str:
        """Make a Groq API call with the given system prompt."""
        if not self.client:
            return (
                "I'm here to help you find the right QBS product and book a demo. "
                "What would you like to know?"
            )
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
                temperature=CHATBOT_CONFIG.get('temperature', 0.7),
                max_tokens=CHATBOT_CONFIG.get('max_tokens', 300),
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Groq error: {e}")
            return "I'm having trouble connecting right now. Please try again in a moment."

    # ─────────────────────────────────────────────────────────────────────────
    # HELPERS
    # ─────────────────────────────────────────────────────────────────────────

    def _extract_name(self, text: str) -> str | None:
        """Extract a person's name from free text."""
        text = re.sub(
            r"(my name is|i'm|i am|this is|it's|its)\s+",
            "", text, flags=re.IGNORECASE
        ).strip()
        words = text.split()
        name_words = [w.capitalize() for w in words if w.isalpha() and len(w) > 1]
        return ' '.join(name_words[:3]) if name_words else None

    def _extract_email(self, text: str) -> str | None:
        """Extract an email address from free text."""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
        match = re.search(pattern, text)
        return match.group(0) if match else None

    def _save_contact(self, contact_data: dict):
        """Save or update contact in Google Sheets (silent — won't crash if unavailable)."""
        if not self.contact_storage:
            return
        try:
            self.contact_storage.save_contact(contact_data)
        except Exception as e:
            print(f"Contact save warning: {e}")

    # ─────────────────────────────────────────────────────────────────────────
    # PUBLIC UTILITY — called from app.py when user picks a product via button
    # ─────────────────────────────────────────────────────────────────────────

    def handle_product_selection(self, product_key: str, booking_data: dict) -> dict:
        """
        Called by app.py when user clicks a product recommendation button.
        Transitions to collect_booking_info state with the selected product.
        """
        product = PRODUCTS.get(product_key)
        if not product:
            return {
                'message': "I couldn't find that product. Please choose from the options shown.",
                'next_state': 'recommend_products',
            }

        self._save_contact({
            'email': booking_data.get('email'),
            'service_interest': product['name'],
            'status': 'Interested',
        })

        return {
            'message': (
                f"Great choice! {product['emoji']} **{product['name']}** — {product['tagline']}.\n\n"
                f"To get the demo scheduled, what's your company name?"
            ),
            'next_state': 'collect_booking_info',
            'booking_data': {'service': product_key},
        }