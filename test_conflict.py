# test_conflict_detection.py
"""
Complete script to test calendar conflict detection
This will show you exactly what's in your calendar and test the overlap logic
"""

from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta
import pytz
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Configuration
SERVICE_ACCOUNT_FILE = os.getenv('SERVICE_ACCOUNT_FILE')
CALENDAR_ID = os.getenv('CALENDAR_ID')
CALENDAR_ID_SALEH = os.getenv('CALENDAR_ID_SALEH')
TIMEZONE = 'Asia/Karachi'
SCOPES = ['https://www.googleapis.com/auth/calendar']

def test_calendar(calendar_id, calendar_name, credentials_file):
    """Test a specific calendar for conflicts"""
    
    print(f"\n{'='*60}")
    print(f"Testing: {calendar_name}")
    print(f"Calendar ID: {calendar_id}")
    print(f"Credentials: {credentials_file}")
    print(f"{'='*60}\n")
    
    try:
        # Initialize calendar service
        credentials = service_account.Credentials.from_service_account_file(
            credentials_file, scopes=SCOPES
        )
        service = build('calendar', 'v3', credentials=credentials)
        tz = pytz.timezone(TIMEZONE)
        
        # Get current time
        now = datetime.now(tz)
        print(f"🕐 Current time: {now.strftime('%Y-%m-%d %I:%M %p %Z')}\n")
        
        # Query next 7 days
        start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
        end_date = start_date + timedelta(days=7)
        
        print(f"📅 Checking calendar from {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}\n")
        
        # Get busy times
        body = {
            "timeMin": start_date.isoformat(),
            "timeMax": end_date.isoformat(),
            "timeZone": TIMEZONE,
            "items": [{"id": calendar_id}]
        }
        
        freebusy = service.freebusy().query(body=body).execute()
        busy_times = freebusy['calendars'][calendar_id].get('busy', [])
        
        print(f"🔍 Found {len(busy_times)} busy periods:\n")
        
        if not busy_times:
            print("   ✅ Calendar is completely free!\n")
            return True
        
        # Parse and display busy times
        busy_periods = []
        for idx, busy in enumerate(busy_times, 1):
            start_str = busy['start'].replace('Z', '+00:00')
            end_str = busy['end'].replace('Z', '+00:00')
            
            busy_start = datetime.fromisoformat(start_str).astimezone(tz)
            busy_end = datetime.fromisoformat(end_str).astimezone(tz)
            
            busy_periods.append({'start': busy_start, 'end': busy_end})
            
            print(f"   {idx}. 📌 BUSY:")
            print(f"      From: {busy_start.strftime('%A, %B %d at %I:%M %p')}")
            print(f"      To:   {busy_end.strftime('%A, %B %d at %I:%M %p')}")
            print(f"      Duration: {int((busy_end - busy_start).total_seconds() / 60)} minutes")
            print()
        
        # Test overlap detection with sample slots
        print(f"🧪 Testing overlap detection logic:\n")
        
        # Generate some test slots for days that have bookings
        test_slots = []
        for busy in busy_periods[:3]:  # Test first 3 busy periods
            # Test slot at exact same time (should conflict)
            test_slots.append({
                'start': busy['start'],
                'end': busy['start'] + timedelta(minutes=30),
                'label': 'Same time as booking'
            })
            
            # Test slot 30 min before (should NOT conflict if booking is long enough)
            test_slots.append({
                'start': busy['start'] - timedelta(minutes=30),
                'end': busy['start'],
                'label': '30min before booking'
            })
            
            # Test slot 30 min after (should NOT conflict)
            test_slots.append({
                'start': busy['end'],
                'end': busy['end'] + timedelta(minutes=30),
                'label': '30min after booking'
            })
        
        for test_slot in test_slots:
            slot_start = test_slot['start']
            slot_end = test_slot['end']
            label = test_slot['label']
            
            # Check for conflicts
            has_conflict = False
            conflicting_period = None
            
            for busy in busy_periods:
                # Overlap logic: start1 < end2 AND start2 < end1
                if slot_start < busy['end'] and busy['start'] < slot_end:
                    has_conflict = True
                    conflicting_period = busy
                    break
            
            status = "❌ CONFLICT" if has_conflict else "✅ AVAILABLE"
            print(f"{status}: {slot_start.strftime('%b %d, %I:%M %p')} ({label})")
            
            if has_conflict:
                print(f"         Conflicts with: {conflicting_period['start'].strftime('%b %d, %I:%M %p')} - {conflicting_period['end'].strftime('%I:%M %p')}")
            print()
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run tests on both calendars"""
    
    print("\n" + "="*60)
    print("CALENDAR CONFLICT DETECTION TEST")
    print("="*60)
    
    # Test Xource calendar (Zehra)
    success1 = test_calendar(
        calendar_id=CALENDAR_ID,
        calendar_name="Xource Calendar (Zehra)",
        credentials_file=SERVICE_ACCOUNT_FILE
    )
    
    # Test Versye calendar (Saleh)
    success2 = test_calendar(
        calendar_id=CALENDAR_ID_SALEH,
        calendar_name="Versye Calendar (Saleh)",
        credentials_file=os.getenv('SERVICE_ACCOUNT_FILE_SALEH', SERVICE_ACCOUNT_FILE)
    )
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Xource Calendar: {'✅ Connected' if success1 else '❌ Failed'}")
    print(f"Versye Calendar: {'✅ Connected' if success2 else '❌ Failed'}")
    print("\n")
    
    if success1 and success2:
        print("🎉 Both calendars are working correctly!")
        print("\nNext steps:")
        print("1. If you see bookings above, try booking those exact times in your app")
        print("2. The app should NOT show those times as available")
        print("3. If they still appear, we have a bug in the app logic (not the calendar)")
    else:
        print("⚠️ Some calendars failed. Check:")
        print("1. Service account JSON files exist")
        print("2. Calendar IDs are correct in .env")
        print("3. Calendars are shared with service account email")

if __name__ == "__main__":
    main()