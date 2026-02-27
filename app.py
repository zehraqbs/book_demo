import streamlit as st
from datetime import datetime
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from calendar_service import CalendarService
    from chatbot_brain import ChatbotBrain
    from config import SERVICES, CALENDAR_MAPPING
    from products import PRODUCTS
    # from email_service import send_booking_confirmation
    IMPORTS_OK = True
except Exception as e:
    IMPORTS_OK = False
    ERROR_MSG = str(e)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────

st.set_page_config(
    page_title="QBS Solutions Assistant",
    page_icon="🤖",
    layout="centered"
)

st.markdown("""
<style>
    .main .block-container { padding-top: 1rem; padding-bottom: 1rem; }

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
        max-width: 75%;
        word-wrap: break-word;
        border: 1px solid #E5E5EA;
        line-height: 1.5;
    }

    .header {
        text-align: center;
        padding-bottom: 1rem;
        margin-bottom: 1rem;
        border-bottom: 1px solid #E5E5EA;
    }

    .header h2 { color: #1D1D1F; margin-bottom: 0.25rem; }
    .header p  { color: #666; margin: 0; }

    /* Product recommendation cards */
    .product-card {
        border: 2px solid #E5E5EA;
        border-radius: 12px;
        padding: 0.9rem 1rem;
        margin: 0.4rem 0;
        background: white;
        transition: border-color 0.2s;
    }
    .product-card:hover { border-color: #007AFF; }
    .product-card-title { font-weight: 600; font-size: 1rem; color: #1D1D1F; }
    .product-card-tagline { color: #555; font-size: 0.88rem; margin-top: 0.15rem; }
    .product-card-match { color: #34C759; font-size: 0.8rem; margin-top: 0.3rem; }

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

    .bot-message ul { margin: 0.5rem 0; padding-left: 1.5rem; }
    .bot-message li { margin: 0.25rem 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# IMPORT CHECK
# ─────────────────────────────────────────────────────────────────────────────

if not IMPORTS_OK:
    st.error(f"Import Error: {ERROR_MSG}")
    st.stop()

# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────────────────

if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'state' not in st.session_state:
    st.session_state.state = 'greeting'
if 'booking' not in st.session_state:
    st.session_state.booking = {}
if 'pending_booking' not in st.session_state:
    st.session_state.pending_booking = None
if 'current_matches' not in st.session_state:
    st.session_state.current_matches = []   # Product recommendation results
if 'calendar_service_cache' not in st.session_state:
    st.session_state.calendar_service_cache = {}
if 'current_calendar' not in st.session_state:
    st.session_state.current_calendar = None

# Test calendar connectivity on first load
if 'calendar' not in st.session_state:
    try:
        test_mapping = CALENDAR_MAPPING['zehra']
        test_cal = CalendarService(
            calendar_id=test_mapping['calendar_id'],
            credentials_file=test_mapping['credentials_file']
        )
        st.session_state.calendar = test_cal.service is not None
    except Exception as e:
        st.session_state.calendar = False

# Init chatbot
if 'chatbot' not in st.session_state:
    try:
        st.session_state.chatbot = ChatbotBrain()
    except Exception as e:
        st.error(f"Chatbot error: {e}")
        st.session_state.chatbot = None

# ─────────────────────────────────────────────────────────────────────────────
# HELPER: GET CALENDAR SERVICE FOR A PRODUCT/SERVICE KEY
# ─────────────────────────────────────────────────────────────────────────────

def get_calendar_for_service(service_key: str) -> CalendarService:
    """Return (cached) CalendarService for the given service key."""
    cache = st.session_state.calendar_service_cache
    if service_key not in cache:
        service_info = SERVICES[service_key]
        calendar_type = service_info.get('calendar_type', 'zehra')
        mapping = CALENDAR_MAPPING[calendar_type]
        cache[service_key] = CalendarService(
            calendar_id=mapping['calendar_id'],
            credentials_file=mapping['credentials_file']
        )
    return cache[service_key]

# ─────────────────────────────────────────────────────────────────────────────
# HELPER: MARKDOWN → HTML (for bullet points in bot messages)
# ─────────────────────────────────────────────────────────────────────────────

def md_to_html(text: str) -> str:
    """Minimal markdown → HTML conversion for chat display."""
    # Bold
    import re
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    # Italic
    text = re.sub(r'_(.+?)_', r'<em>\1</em>', text)
    # Line breaks
    text = text.replace('\n', '<br>')
    return text

# ─────────────────────────────────────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="header">
    <h2>🤖 QBS Solutions Assistant</h2>
    <p>Find the right product and book a demo</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    ai_status = '✅ Ready' if st.session_state.chatbot else '❌ Offline'
    st.markdown(f"<div class='status-badge'>🤖 AI: {ai_status}</div>", unsafe_allow_html=True)
with col2:
    cal_status = '✅ Connected' if st.session_state.get('calendar') else '❌ Offline'
    st.markdown(f"<div class='status-badge'>📅 Calendar: {cal_status}</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# CHAT HISTORY DISPLAY
# ─────────────────────────────────────────────────────────────────────────────

with st.container():
    st.markdown('<div class="chat-container">', unsafe_allow_html=True)

    # Initial greeting message
    if not st.session_state.messages:
        st.markdown("""
        <div class="bot-message">
            👋 Hi! I'm the QBS Solutions Assistant.<br><br>
            I can help you:
            <ul>
                <li>Find the right QBS product for your needs</li>
                <li>Answer questions about any of our products</li>
                <li>Book a product demo</li>
            </ul>
            What brings you here today?
        </div>
        """, unsafe_allow_html=True)

    # Render chat history
    for msg in st.session_state.messages:
        if msg['role'] == 'user':
            st.markdown(f"<div class='user-message'>{msg['content']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='bot-message'>{md_to_html(msg['content'])}</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# STATE: RECOMMEND PRODUCTS — show product cards as clickable buttons
# ─────────────────────────────────────────────────────────────────────────────

if st.session_state.state == 'recommend_products':
    matches = st.session_state.get('current_matches', [])

    if matches:
        st.markdown("**Select a product to book a demo:**")
        for match in matches:
            key = match['key']
            product = PRODUCTS.get(key, {})
            score_pct = int(match.get('score', 0) * 100)
            score_label = f"~{score_pct}% match" if score_pct > 0 else ""

            col_card, col_btn = st.columns([4, 1])
            with col_card:
                st.markdown(f"""
                <div class="product-card">
                    <div class="product-card-title">{match['emoji']} {match['name']}</div>
                    <div class="product-card-tagline">{match['tagline']}</div>
                    {"<div class='product-card-match'>✦ " + score_label + "</div>" if score_label else ""}
                </div>
                """, unsafe_allow_html=True)
            with col_btn:
                st.write("")  # vertical alignment
                if st.button("Select →", key=f"pick_{key}", use_container_width=True):
                    result = st.session_state.chatbot.handle_product_selection(
                        key, st.session_state.booking
                    )
                    st.session_state.booking.update(result.get('booking_data', {}))
                    st.session_state.messages.append({"role": "user", "content": f"I'd like to demo {match['name']}"})
                    st.session_state.messages.append({"role": "assistant", "content": result['message']})
                    st.session_state.state = result['next_state']
                    st.rerun()

        st.markdown("---")

        # Show all products option
        with st.expander("🔍 Browse all QBS products"):
            all_cols = st.columns(2)
            for idx, (key, product) in enumerate(PRODUCTS.items()):
                with all_cols[idx % 2]:
                    if st.button(
                        f"{product['emoji']} {product['name']}",
                        key=f"browse_{key}",
                        use_container_width=True
                    ):
                        result = st.session_state.chatbot.handle_product_selection(
                            key, st.session_state.booking
                        )
                        st.session_state.booking.update(result.get('booking_data', {}))
                        st.session_state.messages.append({"role": "user", "content": f"I'd like to demo {product['name']}"})
                        st.session_state.messages.append({"role": "assistant", "content": result['message']})
                        st.session_state.state = result['next_state']
                        st.rerun()

    else:
        # No matches — show all products
        st.markdown("**Browse our products:**")
        all_cols = st.columns(2)
        for idx, (key, product) in enumerate(PRODUCTS.items()):
            with all_cols[idx % 2]:
                if st.button(
                    f"{product['emoji']} {product['name']}\n{product['tagline']}",
                    key=f"all_{key}",
                    use_container_width=True
                ):
                    result = st.session_state.chatbot.handle_product_selection(
                        key, st.session_state.booking
                    )
                    st.session_state.booking.update(result.get('booking_data', {}))
                    st.session_state.messages.append({"role": "user", "content": f"I'd like to demo {product['name']}"})
                    st.session_state.messages.append({"role": "assistant", "content": result['message']})
                    st.session_state.state = result['next_state']
                    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# STATE: TIME SELECTION
# ─────────────────────────────────────────────────────────────────────────────

if st.session_state.state == 'time_selection' and st.session_state.current_calendar:
    st.markdown("**Available time slots:**")
    slots = st.session_state.booking.get('slots', [])

    if slots:
        days = {}
        for slot in slots[:12]:
            dt  = datetime.fromisoformat(slot['start'])
            day = dt.strftime("%b %d")
            time_str = dt.strftime("%I:%M %p")
            days.setdefault(day, []).append((time_str, slot))

        for day, times in days.items():
            st.markdown(f"**{day}**")
            cols = st.columns(3)
            for idx, (time_str, slot) in enumerate(times):
                with cols[idx % 3]:
                    if st.button(time_str, key=f"slot_{slot['start']}", use_container_width=True):
                        dt = datetime.fromisoformat(slot['start'])
                        formatted_time = dt.strftime("%A, %B %d at %I:%M %p")
                        service_key = st.session_state.booking['service']
                        service = SERVICES[service_key]

                        st.session_state.booking['selected_slot'] = slot
                        st.session_state.messages.append({"role": "user", "content": f"Select {time_str} on {day}"})

                        confirm_msg = (
                            f"<strong>Please confirm your booking:</strong><br><br>"
                            f"<strong>📦 Product:</strong> {service['name']}<br>"
                            f"<strong>🕐 Time:</strong> {formatted_time}<br>"
                            f"<strong>⏱️ Duration:</strong> {service['duration']} minutes<br>"
                            f"<strong>👤 Name:</strong> {st.session_state.booking.get('name', 'N/A')}<br>"
                            f"<strong>📧 Email:</strong> {st.session_state.booking.get('email', 'N/A')}<br>"
                            f"<strong>🏢 Company:</strong> {st.session_state.booking.get('company', 'N/A')}<br><br>"
                            f"Is this correct? Type <strong>Yes</strong> to confirm or <strong>No</strong> to pick a different slot."
                        )
                        st.session_state.messages.append({"role": "assistant", "content": confirm_msg})
                        st.session_state.state = 'confirm_booking'
                        st.rerun()
    else:
        st.warning("No available slots found. Please try again later or contact us directly.")

# ─────────────────────────────────────────────────────────────────────────────
# CHAT INPUT
# ─────────────────────────────────────────────────────────────────────────────

prompt = st.chat_input("Type your message or ask about any product...")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})

    if st.session_state.chatbot:
        with st.spinner("Thinking..."):
            response = st.session_state.chatbot.process_message(
                prompt,
                st.session_state.state,
                st.session_state.booking,
                chat_history=st.session_state.messages,
            )

        # ── BOOKING CONFIRMATION ───────────────────────────────────────────
        if st.session_state.state == 'confirm_booking' and response['message'] == 'confirm_yes':
            slot = st.session_state.booking['selected_slot']

            if st.session_state.get('current_calendar'):
                has_conflict = st.session_state.current_calendar.check_conflict(
                    slot['start'], slot['end']
                )
                if has_conflict:
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": "⚠️ That slot was just booked by someone else. Please select another time."
                    })
                    st.session_state.state = 'time_selection'
                    st.rerun()

                result = st.session_state.current_calendar.create_booking(st.session_state.booking)

                if result['success']:
                    service_key = st.session_state.booking['service']

                    # Update contact to Booked in Google Sheets
                    if st.session_state.chatbot.contact_storage:
                        st.session_state.chatbot._save_contact({
                            'email': st.session_state.booking.get('email'),
                            'name': st.session_state.booking.get('name'),
                            'company': st.session_state.booking.get('company'),
                            'service_interest': SERVICES[service_key]['name'],
                            'requirement': st.session_state.booking.get('requirement'),
                            'status': 'Booked',
                            'booking_id': result['event_id'],
                        })

                    # Send confirmation email via SendGrid
                    # email_result = send_booking_confirmation(
                    #     booking_data=st.session_state.booking,
                    #     calendar_event=result,
                    # )
                    # email_note = (
                    #     "A confirmation email with your calendar invite has been sent to your inbox."
                    #     if email_result['success']
                    #     else "We couldn't send the confirmation email — please note your booking details above."
                    # )

                    service = SERVICES[service_key]
                    confirm = (
                        f"✅ <strong>Booking confirmed!</strong><br><br>"
                        f"<strong>📦 Product:</strong> {service['name']}<br>"
                        f"<strong>🕐 Time:</strong> {datetime.fromisoformat(slot['start']).strftime('%A, %B %d at %I:%M %p')}<br>"
                        f"<strong>⏱️ Duration:</strong> {service['duration']} minutes<br>"
                        f"<strong>📧 Email:</strong> {st.session_state.booking.get('email', 'N/A')}<br><br>"
                        f"📬 {email_note}<br><br>"
                        f"Looking forward to meeting you!"
                    )
                    st.session_state.messages.append({"role": "assistant", "content": confirm})
                else:
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": f"Sorry, booking failed: {result.get('error', 'Unknown error')}. Please try again."
                    })

            st.session_state.state = 'greeting'
            st.session_state.booking = {}
            st.session_state.current_matches = []
            st.rerun()

        # ── NORMAL RESPONSE ────────────────────────────────────────────────
        else:
            st.session_state.state = response['next_state']

            if 'booking_data' in response:
                st.session_state.booking.update(response['booking_data'])

            # Store product matches for card rendering
            if 'matches' in response:
                st.session_state.current_matches = response['matches']

            # Fetch time slots when entering time_selection
            if response['next_state'] == 'time_selection':
                service_key = st.session_state.booking.get('service')
                if service_key:
                    current_cal = get_calendar_for_service(service_key)
                    st.session_state.current_calendar = current_cal
                    service = SERVICES[service_key]
                    slots = current_cal.get_available_slots(
                        days_ahead=7,
                        slot_duration=service['duration']
                    )
                    st.session_state.booking['slots'] = slots

            st.session_state.messages.append({
                "role": "assistant",
                "content": response['message']
            })

    else:
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Chatbot is currently unavailable. Please try again later."
        })

    st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────

st.markdown("---")
st.caption("💡 Ask about any product, describe your challenge, or say 'book a demo' to get started")