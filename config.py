# config.py
"""
Configuration file for QBS Chatbot Calendar System
Centralized settings — modify here, everything else picks up the changes.
"""
import os
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────────────────────────
# GOOGLE CALENDAR
# ─────────────────────────────────────────────────────────────────────────────

SERVICE_ACCOUNT_FILE = os.getenv('SERVICE_ACCOUNT_FILE')
CALENDAR_ID = os.getenv('CALENDAR_ID')
SCOPES = ['https://www.googleapis.com/auth/calendar']
TIMEZONE = 'Asia/Karachi'

# Multi-calendar mapping
# calendar_type in products.py maps to keys here ('zehra' or 'saleh')
CALENDAR_MAPPING = {
    'zehra': {
        'calendar_id': os.getenv('CALENDAR_ID'),
        'owner': 'Zehra',
        'credentials_file': os.getenv('SERVICE_ACCOUNT_FILE'),
    },
    'saleh': {
        'calendar_id': os.getenv('CALENDAR_ID_SALEH'),
        'owner': 'Saleh',
        'credentials_file': os.getenv('SERVICE_ACCOUNT_FILE_SALEH'),
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# SERVICES — maps product keys to bookable demo sessions
# Each key must match a key in products.py PRODUCTS dict
# calendar_type must match a key in CALENDAR_MAPPING above
# ─────────────────────────────────────────────────────────────────────────────

SERVICES = {
    # HR & Recruitment
    'xource_ai': {
        'name': 'Xource.ai Demo',
        'description': 'AI-Powered Recruitment Platform',
        'duration': 60,
        'emoji': '🎯',
        'color': '3',
        'calendar_type': 'zehra',
    },
    # Field Service Management
    'fieldsteps': {
        'name': 'Fieldsteps Demo',
        'description': 'AI-Assisted Field Service Management Ecosystem',
        'duration': 60,
        'emoji': '🔧',
        'color': '2',
        'calendar_type': 'zehra',
    },
    # Operations & Workflow
    'connect_qbs': {
        'name': 'Connect QBS Demo',
        'description': 'Unified Client Ticketing & Workflow Portal',
        'duration': 60,
        'emoji': '🎫',
        'color': '5',
        'calendar_type': 'zehra',
    },
    # Security & Identity
    'lockkeyz': {
        'name': 'Lockkeyz Demo',
        'description': 'Smart Authentication & Secure Access Management',
        'duration': 60,
        'emoji': '🔐',
        'color': '9',
        'calendar_type': 'zehra',
    },
    # Security & Facilities
    'oakenpass': {
        'name': 'OakenPass Demo',
        'description': 'Smart Visitor & Barrier Management System',
        'duration': 60,
        'emoji': '🏢',
        'color': '6',
        'calendar_type': 'zehra',
    },
    # Manufacturing & Quality
    'tahaq': {
        'name': 'TAHAQ Demo',
        'description': 'End-to-End Quality Control & Evaluation System',
        'duration': 60,
        'emoji': '✅',
        'color': '2',
        'calendar_type': 'zehra',
    },
    # Warehouse & Supply Chain
    'neuconnectz': {
        'name': 'NeuConnectz Demo',
        'description': 'Real-Time Warehouse & Supply Chain Control System',
        'duration': 60,
        'emoji': '📦',
        'color': '8',
        'calendar_type': 'zehra',
    },
    # Finance & Procurement
    'waslhub_ai': {
        'name': 'Waslhub.ai Demo',
        'description': 'Intelligent Supplier Invoicing & Collaboration Platform',
        'duration': 60,
        'emoji': '💼',
        'color': '5',
        'calendar_type': 'zehra',
    },
    # Automation & RPA
    'muntq': {
        'name': 'MUNTQ Demo',
        'description': 'Intelligent Low-Code Workflow Automation Platform',
        'duration': 60,
        'emoji': '⚙️',
        'color': '1',
        'calendar_type': 'zehra',
    },
    # Maintenance & Asset Management
    'rebootz': {
        'name': 'Rebootz Demo',
        'description': 'Smart Maintenance Management & Asset Lifecycle Platform',
        'duration': 60,
        'emoji': '🔩',
        'color': '6',
        'calendar_type': 'zehra',
    },
    # AI Vision — Verseye (all → Saleh's calendar)
    'verseye_industry': {
        'name': 'Verseye Industry Demo',
        'description': 'AI Computer Vision for Industrial Automation & Safety',
        'duration': 60,
        'emoji': '🏭',
        'color': '7',
        'calendar_type': 'saleh',
    },
    'verseye_retail': {
        'name': 'Verseye Retail Demo',
        'description': 'AI Computer Vision for Retail Analytics & Store Intelligence',
        'duration': 60,
        'emoji': '🛍️',
        'color': '7',
        'calendar_type': 'saleh',
    },
    'verseye_safety': {
        'name': 'Verseye Safety Demo',
        'description': 'AI-Powered Workplace Safety Monitoring & Compliance',
        'duration': 60,
        'emoji': '🦺',
        'color': '7',
        'calendar_type': 'saleh',
    },
}

# ─────────────────────────────────────────────────────────────────────────────
# GROQ API
# ─────────────────────────────────────────────────────────────────────────────

GROQ_API_KEY = os.getenv('GROQ_API_KEY')

# ─────────────────────────────────────────────────────────────────────────────
# CONTACT STORAGE (Google Sheets)
# ─────────────────────────────────────────────────────────────────────────────

CONTACT_STORAGE = {
    'enabled': True,
    'type': 'google_sheets',
    'spreadsheet_id': os.getenv('CONTACT_SPREADSHEET_ID'),
}

# ─────────────────────────────────────────────────────────────────────────────
# BUSINESS HOURS
# ─────────────────────────────────────────────────────────────────────────────

BUSINESS_HOURS = {
    'start': 9,   # 9 AM
    'end': 17,    # 5 PM
    'timezone': TIMEZONE,
}

# ─────────────────────────────────────────────────────────────────────────────
# PRODUCT MATCHER (RAG settings)
# ─────────────────────────────────────────────────────────────────────────────

PRODUCT_MATCHER_CONFIG = {
    'chroma_db_path': './chroma_db',
    'collection_name': 'qbs_products',
    'embedding_model': 'all-MiniLM-L6-v2',
    'top_n_recommendations': 3,   # How many products to recommend
    'top_n_qa_context': 2,        # How many products to pull context from for Q&A
    'relevance_threshold': 0.6,   # Cosine distance threshold — above this = not relevant
}

# ─────────────────────────────────────────────────────────────────────────────
# CHATBOT BEHAVIOUR
# ─────────────────────────────────────────────────────────────────────────────

CHATBOT_CONFIG = {
    'model': 'llama-3.1-8b-instant',
    'temperature': 0.7,
    'max_tokens': 300,
}

# ─────────────────────────────────────────────────────────────────────────────
# UI
# ─────────────────────────────────────────────────────────────────────────────

UI_CONFIG = {
    'page_title': 'QBS Solutions Chatbot',
    'page_icon': '🤖',
    'primary_color': '#1f77b4',
    'success_color': '#4caf50',
    'warning_color': '#ff9800',
    'error_color': '#f44336',
}

# ─────────────────────────────────────────────────────────────────────────────
# LOGGING
# ─────────────────────────────────────────────────────────────────────────────

LOGGING = {
    'enabled': True,
    'log_file': 'chatbot.log',
    'level': 'INFO',
}