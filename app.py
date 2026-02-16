import streamlit as st
from datetime import datetime
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from calendar_service import CalendarService
    from chatbot_brain import ChatbotBrain
    from config import SERVICES, CALENDAR_MAPPING
    
    IMPORTS_OK = True
except Exception as e:
    IMPORTS_OK = False
    ERROR_MSG = str(e)

# Simple professional page config
st.set_page_config(
    page_title="Consulting Assistant",
    page_icon="💼",
    layout="centered"
)

# Clean, minimal CSS
st.markdown("""
<style>
    /* Remove default padding/margins */
    .main .block-container {
        padding-top: 1rem;
        padding-bottom: 1rem;
    }
    
    /* Chat container */
    .chat-container {
        padding: 0.5rem 0;
        margin-bottom: 1rem;
    }
    
    /* Simple message bubbles */
    .user-message {
        background-color: #007AFF;
        color: white;
        padding: 0.75rem 1rem;
        border-radius: 18px 18px 4px 18px;
        margin: 0.5rem 0 0.5rem auto;
        max-width: 70%;
        word-wrap: break-word;
        line-height: 1.5;
    }
    
    .bot-message {
        background-color: #F2F2F7;
        color: #1D1D1F;
        padding: 0.75rem 1rem;
        border-radius: 18px 18px 18px 4px;
        margin: 0.5rem auto 0.5rem 0;
        max-width: 70%;
        word-wrap: break-word;
        border: 1px solid #E5E5EA;
        line-height: 1.5;
    }
    
    /* Simple header */
    .header {
        text-align: center;
        padding-bottom: 1rem;
        margin-bottom: 1rem;
        border-bottom: 1px solid #E5E5EA;
    }
    
    .header h2 {
        color: #1D1D1F;
        margin-bottom: 0.25rem;
    }
    
    .header p {
        color: #666;
        margin: 0;
    }
    
    /* Service buttons */
    .service-btn {
        border: 2px solid #007AFF;
        border-radius: 10px;
        padding: 0.75rem;
        margin: 0.5rem 0;
        text-align: center;
        background: white;
        transition: all 0.2s;
    }
    
    .service-btn:hover {
        background: #F2F2F7;
    }
    
    /* Time slot buttons */
    .time-btn {
        border: 1px solid #C7C7CC;
        border-radius: 8px;
        padding: 0.5rem;
        margin: 0.25rem;
        background: white;
        width: 100%;
        text-align: center;
    }
    
    .time-btn:hover {
        background: #F2F2F7;
        border-color: #007AFF;
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        background: #34C759;
        color: white;
        border-radius: 12px;
        font-size: 0.85rem;
        margin-right: 0.5rem;
    }
    
    /* Fix for bullet points */
    .bot-message ul {
        margin: 0.5rem 0;
        padding-left: 1.5rem;
    }
    
    .bot-message li {
        margin: 0.25rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Check imports
if not IMPORTS_OK:
    st.error(f"Import Error: {ERROR_MSG}")
    st.stop()

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'state' not in st.session_state:
    st.session_state.state = 'greeting'
if 'booking' not in st.session_state:
    st.session_state.booking = {}
if 'pending_booking' not in st.session_state:
    st.session_state.pending_booking = None  # Store booking details for confirmation
if 'calendar' not in st.session_state:
    try:
        # Don't initialize a specific calendar - we have multiple
        # Just verify that calendar services CAN be created
        st.session_state.calendar_service_cache = {}
        st.session_state.current_calendar = None
        
        # Test connection to verify credentials work
        test_mapping = CALENDAR_MAPPING['xource']
        test_cal = CalendarService(
            calendar_id=test_mapping['calendar_id'],
            credentials_file=test_mapping['credentials_file']
        )
        
        # If test succeeds, set calendar status to True
        st.session_state.calendar = test_cal.service is not None
        
    except Exception as e:
        st.error(f"Calendar error: {e}")
        st.session_state.calendar = False
        st.session_state.current_calendar = None

if 'chatbot' not in st.session_state:
    try:
        st.session_state.chatbot = ChatbotBrain()
    except Exception as e:
        st.error(f"Chatbot error: {e}")
        st.session_state.chatbot = None

# FIXED: Use proper HTML header instead of markdown
st.markdown("""
<div class="header">
    <h2>💼 Consulting Assistant</h2>
    <p>Book meetings and get expert advice</p>
</div>
""", unsafe_allow_html=True)

# Status indicators
# Status indicators
col1, col2 = st.columns(2)
with col1:
    st.markdown(f"<div class='status-badge'>🤖 AI: {'✅ Ready' if st.session_state.chatbot else '❌ Offline'}</div>", unsafe_allow_html=True)
with col2:
    # Show calendar status based on whether credentials are working
    calendar_status = '✅ Connected' if st.session_state.get('calendar') else '❌ Offline'
    st.markdown(f"<div class='status-badge'>📅 Calendar: {calendar_status}</div>", unsafe_allow_html=True)
# Main chat area - Simple container
with st.container():
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)
    
    # Initial greeting
    if not st.session_state.messages:
        # FIXED: Use HTML for bullet points instead of markdown
        greeting = """
        Hello! I'm here to help you book consultations and answer questions about our services.<br><br>
        You can:<br>
        <ul>
        <li>Book a meeting with an expert</li>
        <li>Learn about our services</li>
        <li>Get quick answers to your questions</li>
        </ul>
        <br>
        What would you like to do?
        """
        st.session_state.messages.append({"role": "assistant", "content": greeting})

    # Display messages
    for msg in st.session_state.messages:
        css_class = "user-message" if msg["role"] == "user" else "bot-message"
        # FIXED: Allow HTML rendering for proper line breaks and bullet points
        st.markdown(f'<div class="{css_class}">{msg["content"]}</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)  # Close chat container

# Add this function right before the service selection logic
def get_calendar_for_service(service_key):
    """
    Get calendar service for a specific service
    Uses caching to avoid repeated initialization
    """
    if service_key not in st.session_state.get('calendar_service_cache', {}):
        # Get calendar type for this service
        service_info = SERVICES[service_key]
        calendar_type = service_info.get('calendar_type', 'xource')
        
        # Get calendar ID from mapping
        mapping = CALENDAR_MAPPING[calendar_type]
        
        # Create new calendar service
        calendar_service = CalendarService(
            calendar_id=mapping['calendar_id'],
            credentials_file=mapping['credentials_file'])
        
        
        # Cache it
        if 'calendar_service_cache' not in st.session_state:
            st.session_state.calendar_service_cache = {}
        st.session_state.calendar_service_cache[service_key] = calendar_service
    
    return st.session_state.calendar_service_cache[service_key]

# Service selection
if st.session_state.state == 'service_selection':
    st.markdown("**Select a service:**")
    
    cols = st.columns(2)
    for idx, (key, info) in enumerate(SERVICES.items()):
        with cols[idx % 2]:
            if st.button(
                f"{info['emoji']} {info['name']}\n⏱️ {info['duration']} min",
                key=f"service_{key}",
                use_container_width=True
            ):
                st.session_state.booking['service'] = key
                st.session_state.current_calendar = get_calendar_for_service(key)
                st.session_state.state = 'collect_booking_info'  # Changed from 'collect_info'
                st.session_state.messages.append({"role": "user", "content": f"Select {info['name']}"})
                # Ask for company (we already have name and email from earlier)
                st.session_state.messages.append({"role": "assistant", "content": f"Great! Selected {info['name']}.<br><br>What's your company name?"})
                st.rerun()

# Time slot selection
if st.session_state.state == 'time_selection' and st.session_state.current_calendar:
    st.markdown("**Available time slots:**")
    
    slots = st.session_state.booking.get('slots', [])
    
    if slots:
        # Group by day for better organization
        days = {}
        for slot in slots[:12]:  # Show max 12 slots
            dt = datetime.fromisoformat(slot['start'])
            day = dt.strftime("%b %d")
            time = dt.strftime("%I:%M %p")
            
            if day not in days:
                days[day] = []
            days[day].append((time, slot))
        
        for day, times in days.items():
            st.markdown(f"**{day}**")
            cols = st.columns(3)
            for idx, (time, slot) in enumerate(times):
                with cols[idx % 3]:
                    if st.button(time, key=f"slot_{slot['start']}", use_container_width=True):
                        dt = datetime.fromisoformat(slot['start'])
                        formatted_time = dt.strftime("%A, %B %d at %I:%M %p")
                        
                        st.session_state.booking['selected_slot'] = slot
                        st.session_state.messages.append({"role": "user", "content": f"Select {time} on {day}"})
                        
                        # Show confirmation message
                        service = SERVICES[st.session_state.booking['service']]
                        confirm_msg = f"""<strong>Please confirm your booking:</strong><br><br>
<strong>📅 Service:</strong> {service['name']}<br>
<strong>🕐 Time:</strong> {formatted_time}<br>
<strong>⏱️ Duration:</strong> {service['duration']} minutes<br>
<strong>👤 Name:</strong> {st.session_state.booking.get('name', 'N/A')}<br>
<strong>📧 Email:</strong> {st.session_state.booking.get('email', 'N/A')}<br>
<strong>🏢 Company:</strong> {st.session_state.booking.get('company', 'N/A')}<br><br>
Is this correct? Please type <strong>'yes'</strong> to confirm or <strong>'no'</strong> to choose a different time."""
                        
                        st.session_state.messages.append({"role": "assistant", "content": confirm_msg})
                        st.session_state.state = 'confirm_booking'
                        st.rerun()
    else:
        # Only show this message if there are genuinely no slots
        st.warning("No available slots found. Please try again later or contact support.")

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # Get chatbot response
    if st.session_state.chatbot:
        with st.spinner("Thinking..."):
            response = st.session_state.chatbot.process_message(
                prompt,
                st.session_state.state,
                st.session_state.booking
            )
        
        # Check if this is a confirmation response
        if st.session_state.state == 'confirm_booking' and response['message'] == 'confirm_yes':
            # User confirmed - proceed with booking
            slot = st.session_state.booking['selected_slot']
            
            # Create booking using the current calendar
            if st.session_state.get('current_calendar'):
                has_conflict = st.session_state.current_calendar.check_conflict(
                    slot['start'], 
                    slot['end']
                )
                
                if has_conflict:
                    st.session_state.messages.append({
                        "role": "assistant", 
                        "content": "⚠️ Sorry, this slot was just booked by someone else. Please select another time."
                    })
                    st.session_state.state = 'time_selection'
                    st.rerun()
                
                result = st.session_state.current_calendar.create_booking(st.session_state.booking)

                if result['success']:
                    # Update contact status to "Booked"
                    if st.session_state.chatbot.contact_storage:
                        contact_data = {
                            'email': st.session_state.booking.get('email'),
                            'name': st.session_state.booking.get('name'),
                            'company': st.session_state.booking.get('company'),
                            'service_interest': SERVICES[st.session_state.booking['service']]['name'],
                            'requirement': st.session_state.booking.get('requirement'),
                            'status': 'Booked',
                            'booking_id': result['event_id']
                        }
                        st.session_state.chatbot.contact_storage.save_contact(contact_data)
                    
                    service = SERVICES[st.session_state.booking['service']]
                    confirm = f"""✅ <strong>Booking confirmed!</strong><br><br>
<strong>Details:</strong><br>
- Service: {service['name']}<br>
- Time: {datetime.fromisoformat(slot['start']).strftime("%A, %B %d at %I:%M %p")}<br>
- Duration: {service['duration']} minutes<br>
- Email: {st.session_state.booking.get('email', 'N/A')}<br><br>
You'll receive a calendar invitation shortly. Looking forward to meeting you!"""
                    st.session_state.messages.append({"role": "assistant", "content": confirm})
                else:
                    st.session_state.messages.append({"role": "assistant", "content": f"Sorry, booking failed: {result.get('error', 'Unknown error')}"})

            st.session_state.state = 'greeting'
            st.session_state.booking = {}
            st.rerun()
        else:
            # Normal response handling
            # Update state
            st.session_state.state = response['next_state']
            
            # Update booking data
            if 'booking_data' in response:
                st.session_state.booking.update(response['booking_data'])
            
            # Fetch time slots if needed
            if response['next_state'] == 'time_selection':
                # Get the calendar for the selected service
                if 'service' in st.session_state.booking:
                    service_key = st.session_state.booking['service']
                    service = SERVICES[service_key]

                    # Get the appropriate calendar for this service
                    current_cal = get_calendar_for_service(service_key)
                    st.session_state.current_calendar = current_cal

                    # Fetch slots from the correct calendar
                    slots = current_cal.get_available_slots(
                        days_ahead=7,
                        slot_duration=service['duration']
                    )
                    st.session_state.booking['slots'] = slots
            
            # Add bot response - convert markdown to HTML if needed
            bot_response = response['message']
            # Convert markdown bullet points to HTML
            if "•" in bot_response or "* " in bot_response:
                # Simple conversion for bullet points
                bot_response = bot_response.replace("\n• ", "\n<li>")
                bot_response = bot_response.replace("\n* ", "\n<li>")
                if "<li>" in bot_response:
                    bot_response = bot_response.replace("\n", "<br>")
            
            st.session_state.messages.append({"role": "assistant", "content": bot_response})
    else:
        st.session_state.messages.append({"role": "assistant", "content": "Chatbot is currently unavailable."})
    
    st.rerun()

# Simple footer
st.markdown("---")
st.caption("💡 Tip: Say 'book a meeting' to get started • 📧 Contact: support@consulting.com")