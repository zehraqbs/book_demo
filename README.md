# Consulting Chatbot POC - Setup Guide

## 🎯 Overview
A modular, scalable Streamlit chatbot that handles consulting bookings with Google Calendar integration and conflict prevention.

## 📁 Project Structure

```
project/
├── app.py                 # Main Streamlit application
├── calendar_service.py    # Google Calendar operations
├── chatbot_brain.py       # AI conversation logic (Groq)
├── config.py             # Centralized configuration
├── credentials.json      # Google service account credentials
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## 🚀 Setup Instructions

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Configure Google Calendar

1. Make sure your `credentials.json` file is in the project root
2. Update `config.py` with your Calendar ID:
   ```python
   CALENDAR_ID = 'your-calendar-id@group.calendar.google.com'
   ```

### Step 3: Verify Groq API Key

The API key is already in `config.py`. If you need to change it:
```python
GROQ_API_KEY = 'your-groq-api-key'
```

### Step 4: Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 🎨 Features

### Current Features (MVP)
✅ Interactive chatbot interface  
✅ AI-powered conversation (Groq LLM)  
✅ Service selection (Consultation, Demo, Expert Discussion)  
✅ User information collection (Name, Email, Company, Requirement)  
✅ Real-time availability checking  
✅ Conflict-free booking  
✅ Calendar event creation  
✅ Booking confirmation  

### Future-Ready Features (Disabled, Easy to Enable)
🔧 Video conferencing integration (Google Meet, Jitsi, Zoom)  
🔧 FAQ handling  
🔧 Email notifications  
🔧 Advanced analytics  
🔧 CRM integration  

## 🔧 Configuration Guide

All configurations are in `config.py`:

### Add New Service

```python
SERVICES = {
    # Existing services...
    'new_service': {
        'name': 'New Service Name',
        'description': 'Service description',
        'duration': 45,  # minutes
        'emoji': '🎯',
        'color': '4'
    }
}
```

### Enable Video Conferencing (Later)

```python
VIDEO_CONFERENCE = {
    'enabled': True,  # Change to True
    'provider': 'jitsi',  # or 'google_meet', 'zoom'
    'jitsi_domain': 'meet.jit.si',
}
```

Then update `calendar_service.py` to add video links to event descriptions.

### Change Business Hours

```python
BUSINESS_HOURS = {
    'start': 10,   # 10 AM
    'end': 18,     # 6 PM
    'timezone': 'Asia/Karachi'
}
```

### Enable FAQ (Later)

```python
CHATBOT_CONFIG = {
    'enable_faq': True,  # Change to True
}
```

Create `faq_data.json` with your FAQ content:
```json
{
    "faqs": [
        {
            "question": "What services do you offer?",
            "answer": "We offer consulting, demos, and expert discussions."
        }
    ]
}
```

Update `chatbot_brain.py` to load and search FAQs.

## 📊 How It Works

### Conversation Flow

1. **Greeting**: User lands, bot greets
2. **Service Selection**: User chooses service (buttons)
3. **Info Collection**: Bot collects name, email, company, requirement
4. **Time Selection**: Bot shows available slots (conflict-free)
5. **Confirmation**: Bot creates booking, shows confirmation

### Conflict Prevention

The system prevents booking conflicts by:
1. Querying Google Calendar's FreeBusy API
2. Checking all existing events
3. Showing only genuinely available slots
4. Creating events only after verification

### State Machine

```
greeting → service_selection → collect_info → time_selection → confirm_booking → greeting
```

## 🧪 Testing

### Test Calendar Connection

```python
from calendar_service import CalendarService

calendar = CalendarService()
slots = calendar.get_available_slots(days_ahead=3)
print(f"Found {len(slots)} available slots")
```

### Test Chatbot AI

```python
from chatbot_brain import ChatbotBrain

bot = ChatbotBrain()
response = bot.process_message("I want to book a demo", "greeting", {})
print(response['message'])
```

## 🔐 Security Notes

- Keep `credentials.json` secure (add to `.gitignore`)
- Keep `GROQ_API_KEY` secure (use environment variables in production)
- Never commit sensitive credentials to version control

## 📈 Scaling Guide

### Adding Video Conferencing

1. Choose provider (Jitsi is easiest)
2. Update `VIDEO_CONFERENCE` in `config.py`
3. Modify `create_booking()` in `calendar_service.py`:

```python
# Add to event description
video_link = f"https://meet.jit.si/booking-{event_id}"
event['description'] += f"\n\n📹 Join Meeting: {video_link}"
```

### Adding FAQ System

1. Create `faq_handler.py`:
```python
class FAQHandler:
    def search_faq(self, question):
        # Implement semantic search or keyword matching
        pass
```

2. Integrate in `chatbot_brain.py`:
```python
if self.faq_enabled:
    faq_answer = self.faq_handler.search_faq(user_message)
    if faq_answer:
        return faq_answer
```

### Adding Email Notifications

1. Update `EMAIL_CONFIG` in `config.py`
2. Create `email_service.py`:
```python
def send_confirmation_email(booking_data):
    # Send email using SMTP
    pass
```

3. Call in `create_booking()`:
```python
if EMAIL_CONFIG['enabled']:
    send_confirmation_email(booking_data)
```

## 🐛 Troubleshooting

### No available slots showing
- Check business hours in `config.py`
- Verify calendar is shared with service account
- Check if calendar has conflicting events

### Calendar events not created
- Verify `credentials.json` is valid
- Check service account has "Make changes to events" permission
- Check Calendar ID is correct

### Chatbot not responding
- Verify Groq API key is valid
- Check internet connection
- Check Groq API status

## 📞 Support

For issues or questions:
- Check logs in `chatbot.log`
- Review error messages in terminal
- Verify all configurations in `config.py`

## 🎯 Next Steps

1. ✅ Test booking flow end-to-end
2. 🔧 Add video conferencing when needed
3. 🔧 Implement FAQ system when needed
4. 🔧 Add email notifications when needed
5. 🔧 Integrate with CRM when needed

## 📝 License

This is a POC (Proof of Concept) project.