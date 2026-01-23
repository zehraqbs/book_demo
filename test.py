# test_app_logic.py
from calendar_service import CalendarService
from config import CALENDAR_MAPPING
import pytz
from datetime import datetime

# Test the exact logic your app uses
calendar = CalendarService(
    calendar_id=CALENDAR_MAPPING['versye']['calendar_id'],
    credentials_file=CALENDAR_MAPPING['versye']['credentials_file']
)

# Test for Jan 24, 2026 (from your test output)
tz = pytz.timezone('Asia/Karachi')
test_date = datetime(2026, 1, 24, 14, 0, 0, tzinfo=tz)  # Jan 24, 2:00 PM

print(f"\n🎯 Testing slots around {test_date.strftime('%b %d, %I:%M %p')}")
print("Known busy: 2:00 PM - 3:00 PM")

slots = calendar.get_available_slots(days_ahead=1, slot_duration=60)

print(f"\nFound {len(slots)} slots")
for slot in slots:
    slot_dt = datetime.fromisoformat(slot['start']).astimezone(tz)
    if slot_dt.date() == test_date.date():
        print(f"  {slot_dt.strftime('%I:%M %p')}")