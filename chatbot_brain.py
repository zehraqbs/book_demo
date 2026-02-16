from groq import Groq
from config import GROQ_API_KEY, SERVICES, CONTACT_STORAGE
import re

# Import contact storage if enabled
if CONTACT_STORAGE.get('enabled'):
    try:
        from contact_storage import ContactStorage
    except ImportError:
        print("Warning: contact_storage.py not found")
        ContactStorage = None
else:
    ContactStorage = None

class ChatbotBrain:
    """Handles chatbot conversation logic and AI responses"""
    
    def __init__(self):
        """Initialize Groq AI client and contact storage"""
        try:
            self.client = Groq(api_key=GROQ_API_KEY)
            self.model = "llama-3.1-8b-instant"
        except Exception as e:
            print(f"Warning: Groq client initialization failed: {e}")
            self.client = None
            self.model = "llama-3.1-8b-instant"
        
        # Initialize contact storage
        if CONTACT_STORAGE.get('enabled') and ContactStorage:
            try:
                self.contact_storage = ContactStorage(
                    spreadsheet_id=CONTACT_STORAGE['spreadsheet_id']
                )
                print("✅ Contact storage initialized")
            except Exception as e:
                print(f"⚠️ Contact storage initialization failed: {e}")
                self.contact_storage = None
        else:
            self.contact_storage = None
    
    def process_message(self, user_message, current_state, booking_data):
        """
        Process user message and determine next action
        
        Args:
            user_message: User's input text
            current_state: Current conversation state
            booking_data: Current booking information
            
        Returns:
            Dictionary with response message and next state
        """
        user_message_lower = user_message.lower().strip()
        
        # State machine logic
        if current_state == 'greeting':
            return self._handle_greeting(user_message_lower, booking_data)
        
        elif current_state == 'collect_basic_info':
            return self._handle_basic_info_collection(user_message, booking_data)
        
        elif current_state == 'service_selection':
            # This state is handled by buttons in UI
            return {
                'message': 'Please select a service from the options above.',
                'next_state': 'service_selection'
            }
        
        elif current_state == 'collect_booking_info':
            return self._handle_booking_info_collection(user_message, booking_data)
        
        elif current_state == 'time_selection':
            # This state is handled by buttons in UI
            return {
                'message': 'Please select an available time slot from the options above.',
                'next_state': 'time_selection'
            }
        
        elif current_state == 'confirm_booking':
            return self._handle_booking_confirmation(user_message_lower, booking_data)
        
        else:
            return self._handle_greeting(user_message_lower, booking_data)
    
    def _handle_greeting(self, user_message, booking_data):
        """Handle initial greeting and service inquiry"""
        
        # Check for booking intent
        booking_keywords = ['book', 'schedule', 'meeting', 'demo', 'consultation', 'appointment']
        if any(keyword in user_message for keyword in booking_keywords):
            # Check if we already have basic info
            if 'name' in booking_data and 'email' in booking_data:
                # Already have info, go straight to service selection
                service_list = "\n".join([f"• {info['emoji']} **{info['name']}** - {info['duration']} minutes" 
                                         for info in SERVICES.values()])
                
                response = f"""
Great {booking_data['name']}! Let's schedule a meeting.

{service_list}

Which service would you like to book?
                """
                return {
                    'message': response.strip(),
                    'next_state': 'service_selection'
                }
            else:
                # Need basic info first
                return {
                    'message': "Great! I'd love to help you schedule a meeting. First, may I have your name?",
                    'next_state': 'collect_basic_info',
                    'booking_data': {'interaction_type': 'booking'}
                }
        
        # Check for service inquiry
        service_keywords = ['service', 'offer', 'help', 'what do you do', 'consulting', 'provide']
        if any(keyword in user_message for keyword in service_keywords):
            service_list = "\n".join([f"• {info['emoji']} **{info['name']}** - {info['description']}" 
                                     for info in SERVICES.values()])
            
            response = f"""
We offer the following consulting services:

{service_list}

I'd be happy to send you more details via email. What's your name?
            """
            return {
                'message': response.strip(),
                'next_state': 'collect_basic_info',
                'booking_data': {'interaction_type': 'inquiry'}
            }
        
        # General AI response using Groq
        ai_response = self._get_ai_response(user_message)
        
        # Always try to collect contact info for follow-up
        return {
            'message': ai_response + "\n\nBy the way, I can send you more information via email. What's your name?",
            'next_state': 'collect_basic_info',
            'booking_data': {'interaction_type': 'general'}
        }
    
    def _handle_basic_info_collection(self, user_message, booking_data):
        """
        Collect basic contact info (name + email) early in conversation
        This ensures we capture leads even if they don't book
        """
        
        # Step 1: Collect name
        if 'name' not in booking_data:
            name = self._extract_name(user_message)
            if name:
                return {
                    'message': f"Nice to meet you, {name}! And what's your email address?",
                    'next_state': 'collect_basic_info',
                    'booking_data': {'name': name}
                }
            else:
                return {
                    'message': "I didn't catch your name. Could you please tell me your full name?",
                    'next_state': 'collect_basic_info'
                }
        
        # Step 2: Collect email and SAVE TO SHEET
        elif 'email' not in booking_data:
            email = self._extract_email(user_message)
            if email:
                # SAVE CONTACT IMMEDIATELY
                contact_data = {
                    'name': booking_data.get('name'),
                    'email': email,
                    'status': 'Lead',
                    'source': 'Chatbot'
                }
                
                if self.contact_storage:
                    result = self.contact_storage.save_contact(contact_data)
                    if result['success']:
                        print(f"✅ Lead captured: {booking_data.get('name')} ({email})")
                
                # Now ask what they want to do
                interaction_type = booking_data.get('interaction_type', 'general')
                
                if interaction_type == 'booking':
                    # They wanted to book
                    service_list = "\n".join([f"• {info['emoji']} **{info['name']}** - {info['duration']} minutes" 
                                             for info in SERVICES.values()])
                    
                    response = f"""
Perfect! Thanks {booking_data['name']}. 

{service_list}

Which service would you like to book?
                    """
                    return {
                        'message': response.strip(),
                        'next_state': 'service_selection',
                        'booking_data': {'email': email}
                    }
                else:
                    # They were just inquiring
                    response = f"""
Thanks {booking_data['name']}! I've got your email ({email}).

Would you like to:
1. Book a demo/consultation now
2. Just get more information (we'll follow up via email)

What would you prefer?
                    """
                    return {
                        'message': response.strip(),
                        'next_state': 'greeting',  # Go back to greeting to handle their choice
                        'booking_data': {'email': email}
                    }
            else:
                return {
                    'message': "Please provide a valid email address (e.g., name@company.com)",
                    'next_state': 'collect_basic_info'
                }
        
        return {
            'message': "Let me know how I can help you!",
            'next_state': 'greeting'
        }
    
    def _handle_booking_info_collection(self, user_message, booking_data):
        """
        Collect additional booking information (company, requirement)
        This happens AFTER service is selected
        """
        
        # Step 1: Collect company
        if 'company' not in booking_data:
            company = user_message.strip()
            
            # Update contact in sheet with company info
            if self.contact_storage and 'email' in booking_data:
                contact_data = {
                    'email': booking_data['email'],
                    'company': company,
                    'service_interest': SERVICES[booking_data['service']]['name'],
                    'status': 'Interested'
                }
                self.contact_storage.save_contact(contact_data)
            
            return {
                'message': f"Great! And could you briefly describe what you'd like to discuss in the meeting?",
                'next_state': 'collect_booking_info',
                'booking_data': {'company': company}
            }
        
        # Step 2: Collect requirement and move to time selection
        elif 'requirement' not in booking_data:
            requirement = user_message.strip()
            
            # Update contact in sheet with requirement
            if self.contact_storage and 'email' in booking_data:
                contact_data = {
                    'email': booking_data['email'],
                    'requirement': requirement,
                    'status': 'Ready to Book'
                }
                self.contact_storage.save_contact(contact_data)
            
            return {
                'message': f"Perfect! Let me show you available time slots...",
                'next_state': 'time_selection',
                'booking_data': {'requirement': requirement}
            }
        
        return {
            'message': "Something went wrong. Let's start over.",
            'next_state': 'greeting'
        }
    
    def _handle_booking_confirmation(self, user_message, booking_data):
        """
        Handle booking confirmation before creating the calendar event
        NEW STATE for confirmation
        """
        
        yes_keywords = ['yes', 'confirm', 'book', 'proceed', 'correct', 'right', 'yep', 'sure']
        no_keywords = ['no', 'cancel', 'change', 'wrong', 'nope', 'edit']
        
        if any(word in user_message for word in yes_keywords):
            return {
                'message': 'confirm_yes',  # Special flag for app.py to proceed with booking
                'next_state': 'confirm_booking'
            }
        elif any(word in user_message for word in no_keywords):
            return {
                'message': "No problem! Let me show you the available time slots again so you can pick a different one.",
                'next_state': 'time_selection'
            }
        else:
            return {
                'message': "Please reply with 'Yes' to confirm or 'No' to choose a different time slot.",
                'next_state': 'confirm_booking'
            }
    
    def _extract_name(self, text):
        """Extract name from text using simple heuristics"""
        # Remove common prefixes
        text = re.sub(r"(my name is|i'm|i am|this is|it's)\s+", "", text, flags=re.IGNORECASE)
        
        # Extract capitalized words (likely names)
        words = text.split()
        name_words = [word.capitalize() for word in words if word.isalpha() and len(word) > 1]
        
        if name_words:
            # Take first 2-3 words as name
            return ' '.join(name_words[:3])
        
        return None
    
    def _extract_email(self, text):
        """Extract email from text using regex"""
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        match = re.search(email_pattern, text)
        
        if match:
            return match.group(0)
        
        return None
    
    def _get_ai_response(self, user_message):
        """Get AI-generated response using Groq"""
        if not self.client:
            return "I'm here to help! You can ask me about our services or book a meeting. What would you like to know?"
        
        try:
            system_prompt = """You are a helpful consulting assistant chatbot. 
            You help users learn about consulting services and book meetings.
            Be friendly, professional, and concise.
            If asked about services, mention: Consultation, Product Demo, and Expert Discussion.
            Always encourage users to book a meeting if relevant.
            Keep responses under 100 words."""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message}
                ],
                temperature=0.7,
                max_tokens=200
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"Error getting AI response: {e}")
            return "I'm here to help! You can ask me about our services or book a meeting. What would you like to know?"