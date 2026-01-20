"""
Simple test script to verify all components are working
Run this BEFORE running the Streamlit app
"""

print("=" * 60)
print("TESTING CHATBOT COMPONENTS")
print("=" * 60)

# Test 1: Check files exist
print("\n1️⃣ Checking if files exist...")
import os

required_files = [
    'config.py',
    'calendar_service.py', 
    'chatbot_brain.py',
    'app.py',
    'mimetic-maxim-484811-b1-a1183d928c29.json'
]

for file in required_files:
    if os.path.exists(file):
        print(f"   ✅ {file} found")
    else:
        print(f"   ❌ {file} MISSING!")

# Test 2: Check imports
print("\n2️⃣ Testing imports...")
try:
    from config import SERVICES, CALENDAR_ID, GROQ_API_KEY
    print("   ✅ config.py imported successfully")
    print(f"   📋 Services defined: {len(SERVICES)}")
    print(f"   📅 Calendar ID: {CALENDAR_ID[:20]}...")
    print(f"   🤖 Groq API Key: {GROQ_API_KEY[:20]}...")
except Exception as e:
    print(f"   ❌ config.py import failed: {e}")

try:
    from calendar_service import CalendarService
    print("   ✅ calendar_service.py imported successfully")
except Exception as e:
    print(f"   ❌ calendar_service.py import failed: {e}")

try:
    from chatbot_brain import ChatbotBrain
    print("   ✅ chatbot_brain.py imported successfully")
except Exception as e:
    print(f"   ❌ chatbot_brain.py import failed: {e}")

# Test 3: Check Google Calendar connection
print("\n3️⃣ Testing Google Calendar connection...")
try:
    calendar = CalendarService()
    print("   ✅ Calendar service initialized")
    
    # Try to get available slots
    slots = calendar.get_available_slots(days_ahead=2, slot_duration=30)
    print(f"   ✅ Found {len(slots)} available slots")
    
    if len(slots) > 0:
        print(f"   📅 First slot: {slots[0]['start']}")
    
except Exception as e:
    print(f"   ❌ Calendar test failed: {e}")

# Test 4: Check Groq AI
print("\n4️⃣ Testing Groq AI (Chatbot Brain)...")
try:
    chatbot = ChatbotBrain()
    print("   ✅ Chatbot initialized")
    
    # Test message processing
    response = chatbot.process_message("hello", "greeting", {})
    print(f"   ✅ AI Response received")
    print(f"   💬 Response: {response['message'][:100]}...")
    
except Exception as e:
    print(f"   ❌ Chatbot test failed: {e}")

# Test 5: Check required packages
print("\n5️⃣ Checking required packages...")
packages = {
    'streamlit': 'streamlit',
    'google.oauth2': 'google-auth',
    'googleapiclient': 'google-api-python-client',
    'groq': 'groq',
    'pytz': 'pytz'
}

for module, package in packages.items():
    try:
        __import__(module)
        print(f"   ✅ {package}")
    except ImportError:
        print(f"   ❌ {package} - Run: pip install {package}")

print("\n" + "=" * 60)
print("TESTING COMPLETE")
print("=" * 60)

print("\n📝 NEXT STEPS:")
print("   If all tests passed ✅, run: streamlit run app.py")
print("   If any tests failed ❌, fix the issues first")
print("\n" + "=" * 60)