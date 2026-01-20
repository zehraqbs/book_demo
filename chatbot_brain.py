from groq import Groq
from config import GROQ_API_KEY, SERVICES
import re

class ChatbotBrain:
    """Handles chatbot conversation logic and AI responses"""
    
    def __init__(self):
        """Initialize Groq AI client"""
        try:
            self.client = Groq(api_key=GROQ_API_KEY)
            self.model = "llama-3.1-8b-instant"
        except Exception as e:
            print(f"Warning: Groq client initialization failed: {e}")
            self.client = None
            self.model = "llama-3.1-8b-instant"
    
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
            return self._handle_greeting(user_message_lower)
        
        elif current_state == 'service_selection':
            # This state is handled by buttons in UI
            return {
                'message': 'Please select a service from the options above.',
                'next_state': 'service_selection'
            }
        
        elif current_state == 'collect_info':
            return self._handle_info_collection(user_message, booking_data)
        
        elif current_state == 'time_selection':
            # This state is handled by buttons in UI
            return {
                'message': 'Please select an available time slot from the options above.',
                'next_state': 'time_selection'
            }
        
        elif current_state == 'confirm_booking':
            return self._handle_confirmation(user_message_lower)
        
        else:
            return self._handle_greeting(user_message_lower)
    
    def _handle_greeting(self, user_message):
        """Handle initial greeting and service inquiry"""
        
        # Check for booking intent
        booking_keywords = ['book', 'schedule', 'meeting', 'demo', 'consultation', 'appointment']
        if any(keyword in user_message for keyword in booking_keywords):
            service_list = "\n".join([f"• {info['emoji']} **{info['name']}** - {info['duration']} minutes" 
                                     for info in SERVICES.values()])
            
            response = f"""
Great! I can help you schedule a meeting. We offer the following services:

{service_list}

Which service are you interested in?
            """
            return {
                'message': response.strip(),
                'next_state': 'service_selection'
            }
        
        # Check for service inquiry
        service_keywords = ['service', 'offer', 'help', 'what do you do', 'consulting']
        if any(keyword in user_message for keyword in service_keywords):
            service_list = "\n".join([f"• {info['emoji']} **{info['name']}** - {info['description']}" 
                                     for info in SERVICES.values()])
            
            response = f"""
We offer the following consulting services:

{service_list}

Would you like to book a meeting for any of these services?
            """
            return {
                'message': response.strip(),
                'next_state': 'greeting'
            }
        
        # General AI response using Groq
        ai_response = self._get_ai_response(user_message)
        
        return {
            'message': ai_response + "\n\nWould you like to book a consultation? Just say 'book a meeting' to get started!",
            'next_state': 'greeting'
        }
    
    def _handle_info_collection(self, user_message, booking_data):
        """Collect user information step by step"""
        
        # Step 1: Collect name
        if 'name' not in booking_data:
            name = self._extract_name(user_message)
            if name:
                return {
                    'message': f"Nice to meet you, {name}! What's your email address?",
                    'next_state': 'collect_info',
                    'booking_data': {'name': name}
                }
            else:
                return {
                    'message': "I didn't catch your name. Could you please tell me your full name?",
                    'next_state': 'collect_info'
                }
        
        # Step 2: Collect email
        elif 'email' not in booking_data:
            email = self._extract_email(user_message)
            if email:
                return {
                    'message': f"Great! And what's your company name?",
                    'next_state': 'collect_info',
                    'booking_data': {'email': email}
                }
            else:
                return {
                    'message': "Please provide a valid email address.",
                    'next_state': 'collect_info'
                }
        
        # Step 3: Collect company
        elif 'company' not in booking_data:
            company = user_message.strip()
            return {
                'message': f"Perfect! Finally, could you briefly describe what you'd like to discuss or your requirement?",
                'next_state': 'collect_info',
                'booking_data': {'company': company}
            }
        
        # Step 4: Collect requirement and move to time selection
        elif 'requirement' not in booking_data:
            requirement = user_message.strip()
            return {
                'message': f"Thank you! I have all the information I need. Let me show you available time slots...",
                'next_state': 'time_selection',
                'booking_data': {'requirement': requirement}
            }
        
        return {
            'message': "Something went wrong. Let's start over. What's your name?",
            'next_state': 'collect_info'
        }
    
    def _handle_confirmation(self, user_message):
        """Handle post-booking conversation"""
        
        if any(word in user_message for word in ['yes', 'book', 'another', 'more']):
            return {
                'message': "Sure! What would you like to do?",
                'next_state': 'greeting'
            }
        
        return {
            'message': "Thank you for using our service! Feel free to reach out if you need anything else. Have a great day! 👋",
            'next_state': 'greeting'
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