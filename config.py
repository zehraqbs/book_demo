# config.py
"""
Configuration file for Chatbot Calendar System
Centralized settings for easy modification and scaling
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Google Calendar API Configuration
SERVICE_ACCOUNT_FILE = os.getenv('SERVICE_ACCOUNT_FILE')
CALENDAR_ID = os.getenv('CALENDAR_ID')
SCOPES = ['https://www.googleapis.com/auth/calendar']
TIMEZONE = 'Asia/Karachi'

# ========== ADD THIS NEW SECTION ========== #
# Multi-Calendar Mapping Configuration
CALENDAR_MAPPING = {
    'xource': {  # This matches your 'demo' service from SERVICES
        'calendar_id': os.getenv('CALENDAR_ID'),  # Your original calendar
        'owner': 'Zehra',
        'credentials_file': SERVICE_ACCOUNT_FILE  # Original credentials
    },
    'versye': {  # New product - you'll need to add to SERVICES later
        'calendar_id': os.getenv('CALENDAR_ID_SALEH'),  # Add to .env file
        'owner': 'Saleh',
        'credentials_file': os.getenv('SERVICE_ACCOUNT_FILE_SALEH')  # Optional separate creds
    }
}

# Default calendar (for backward compatibility)
DEFAULT_CALENDAR_ID = CALENDAR_MAPPING['xource']['calendar_id']

# Groq API Configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

# Contact Storage Configuration
CONTACT_STORAGE = {
    'enabled': True,  # Set to False to disable contact storage
    'type': 'google_sheets',  # Currently only supports google_sheets
    'spreadsheet_id': os.getenv('CONTACT_SPREADSHEET_ID'),  # Add to .env file
}

# Business Hours Configuration
BUSINESS_HOURS = {
    'start': 9,   # 9 AM
    'end': 17,    # 5 PM
    'timezone': TIMEZONE
}

# Service Definitions
# Structure: Easy to add new services or modify existing ones
SERVICES = {
    # Current services (for Xource product)
    'xource_demo': {
        'name': 'Xource Demo',
        'description': 'Live demonstration of Xource product',
        'duration': 60,
        'emoji': '🎯',
        'color': '3',
        'calendar_type': 'xource'  # Books to Zehra's calendar
    },
    'versye_demo': {
        'name': 'Versye Demo', 
        'description': 'Live demonstration of Versye product',
        'duration': 60,
        'emoji': '🚀',
        'color': '7',
        'calendar_type': 'versye'  # Books to Saleh's calendar
    },
    'consultation': {
        'name': 'Free Consultation',
        'description': 'Initial consultation to discuss your needs',
        'duration': 30,
        'emoji': '💬',
        'color': '2',
        'calendar_type': 'xource'  # Default to Xource team
    }
}

# Video Conferencing Configuration (For future use)
VIDEO_CONFERENCE = {
    'enabled': False,  # Set to True when ready to add video links
    'provider': 'google_meet',  # Options: 'google_meet', 'jitsi', 'zoom', 'whereby'
    'jitsi_domain': 'meet.jit.si',  # For Jitsi integration
    'zoom_api_key': '',  # For Zoom integration
    'whereby_room': ''  # For Whereby integration
}

# Email Configuration (For future use)
EMAIL_CONFIG = {
    'enabled': False,  # Set to True when ready to send emails
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': '',
    'sender_password': '',  # Use app password, not actual password
}

# Chatbot Behavior Configuration
CHATBOT_CONFIG = {
    'model': 'llama-3.1-8b-instant',  # Groq model
    'temperature': 0.7,
    'max_tokens': 200,
    'enable_faq': False,  # Set to True when FAQ is implemented
}

# FAQ Configuration (For future use)
FAQ_DATABASE = {
    'enabled': False,  # Set to True when implementing FAQ
    'file_path': 'faq_data.json',  # Path to FAQ JSON file
    'embedding_model': 'sentence-transformers',  # For semantic search
}

# Logging Configuration
LOGGING = {
    'enabled': True,
    'log_file': 'chatbot.log',
    'level': 'INFO'
}

# UI Configuration
UI_CONFIG = {
    'page_title': 'Consulting Chatbot',
    'page_icon': '🤖',
    'primary_color': '#1f77b4',
    'success_color': '#4caf50',
    'warning_color': '#ff9800',
    'error_color': '#f44336'
}