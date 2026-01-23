from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime, timedelta
from config import SERVICE_ACCOUNT_FILE, CALENDAR_ID, SCOPES, TIMEZONE, BUSINESS_HOURS, SERVICES, CALENDAR_MAPPING
import pytz

class CalendarService:
    """Handles all Google Calendar operations"""
    
    def __init__(self, calendar_id=None, credentials_file=None):
        """Initialize Google Calendar service"""
        try:
            creds_file = credentials_file or SERVICE_ACCOUNT_FILE
            credentials = service_account.Credentials.from_service_account_file(
                creds_file, scopes=SCOPES
            )
            self.service = build('calendar', 'v3', credentials=credentials)
            self.calendar_id = calendar_id or CALENDAR_ID
            self.timezone = pytz.timezone(TIMEZONE)
        except Exception as e:
            print(f"Error initializing calendar service: {e}")
            self.service = None
    
    def get_available_slots(self, days_ahead=7, slot_duration=60):
        """
        Get available time slots for booking

        Args:
            days_ahead: Number of days to look ahead
            slot_duration: Duration of each slot in minutes

        Returns:
            List of available slots with start and end times
        """
        if not self.service:
            return []

        available_slots = []
        now = datetime.now(self.timezone)

        # Start from next business day
        start_date = now + timedelta(days=1)
        start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)

        end_date = start_date + timedelta(days=days_ahead)

        try:
            # Query busy times
            body = {
                "timeMin": start_date.isoformat(),
                "timeMax": end_date.isoformat(),
                "timeZone": TIMEZONE,
                "items": [{"id": self.calendar_id}]
            }

            freebusy = self.service.freebusy().query(body=body).execute()
            busy_times = freebusy['calendars'][self.calendar_id].get('busy', [])

            # DEBUG: Print busy times
            print(f"\n🔍 DEBUG: Found {len(busy_times)} busy periods for calendar {self.calendar_id}")
            for busy in busy_times:
                print(f"   Busy: {busy['start']} to {busy['end']}")

            # Convert busy times to timezone-aware datetime objects
            busy_periods = []
            for busy in busy_times:
                # Handle both 'Z' and timezone offset formats
                start_str = busy['start'].replace('Z', '+00:00')
                end_str = busy['end'].replace('Z', '+00:00')

                busy_start = datetime.fromisoformat(start_str).astimezone(self.timezone)
                busy_end = datetime.fromisoformat(end_str).astimezone(self.timezone)

                busy_periods.append({
                    'start': busy_start,
                    'end': busy_end
                })
                
                print(f"   📅 Converted: {busy_start.strftime('%b %d, %I:%M %p')} - {busy_end.strftime('%I:%M %p')}")

            # Generate time slots
            current_date = start_date

            while current_date < end_date:
                # Skip weekends
                if current_date.weekday() >= 5:
                    current_date += timedelta(days=1)
                    continue
                
                # Generate slots for business hours
                for hour in range(BUSINESS_HOURS['start'], BUSINESS_HOURS['end']):
                    for minute in [0, 30]:  # Every 30 minutes
                        slot_start = current_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
                        slot_end = slot_start + timedelta(minutes=slot_duration)

                        # Skip if slot end goes beyond business hours
                        if slot_end.hour >= BUSINESS_HOURS['end'] or (slot_end.hour == BUSINESS_HOURS['end'] and slot_end.minute > 0):
                            continue
                        
                        # Skip if slot is in the past
                        if slot_start <= now:
                            continue
                        
                        # FIXED: Check if slot conflicts with busy times using proper overlap detection
                        is_available = self._is_slot_available(slot_start, slot_end, busy_periods)
                        
                        if is_available:
                            print(f"   ✅ Available: {slot_start.strftime('%b %d, %I:%M %p')}")
                            available_slots.append({
                                'start': slot_start.isoformat(),
                                'end': slot_end.isoformat()
                            })
                        else:
                            print(f"   ❌ Blocked: {slot_start.strftime('%b %d, %I:%M %p')}")

                current_date += timedelta(days=1)

            print(f"\n📊 Total available slots: {len(available_slots)}")
            return available_slots

        except Exception as e:
            print(f"Error fetching available slots: {e}")
            import traceback
            traceback.print_exc()
            return []
    
    def _is_slot_available(self, slot_start, slot_end, busy_periods):
        """
        Check if a time slot is available (doesn't overlap with any busy period)
        
        Args:
            slot_start: datetime object for slot start
            slot_end: datetime object for slot end
            busy_periods: list of dicts with 'start' and 'end' datetime objects
            
        Returns:
            True if slot is available, False if it conflicts
        """
        for busy in busy_periods:
            # Two time periods overlap if:
            # slot_start < busy_end AND busy_start < slot_end
            if slot_start < busy['end'] and busy['start'] < slot_end:
                print(f"      ⚠️ Conflict detected: Slot {slot_start.strftime('%I:%M %p')}-{slot_end.strftime('%I:%M %p')} overlaps with {busy['start'].strftime('%I:%M %p')}-{busy['end'].strftime('%I:%M %p')}")
                return False
        
        return True
    
    def create_booking(self, booking_data):
        """
        Create a calendar event for booking
        
        Args:
            booking_data: Dictionary containing booking information
            
        Returns:
            Dictionary with success status and event details
        """
        if not self.service:
            return {'success': False, 'error': 'Calendar service not initialized'}
        
        try:
            service_key = booking_data['service']
            service_info = SERVICES[service_key]
            slot = booking_data['selected_slot']
            
            event = {
                'summary': f"{service_info['name']} - {booking_data['name']}",
                'description': f"""
Booking Details:
──────────────────────────────
👤 Client Name: {booking_data['name']}
📧 Email: {booking_data['email']}
🏢 Company: {booking_data.get('company', 'Not provided')}
💼 Service: {service_info['name']}
📋 Requirement: {booking_data.get('requirement', 'Not provided')}

──────────────────────────────
🔹 VIDEO MEETING:
Consultant will send Google Meet link via email before the meeting.

──────────────────────────────
📞 CONTACT:
For any changes, please email: support@yourcompany.com

Booked via: Automated Chatbot
                """.strip(),
                'start': {
                    'dateTime': slot['start'],
                    'timeZone': TIMEZONE,
                },
                'end': {
                    'dateTime': slot['end'],
                    'timeZone': TIMEZONE,
                },
                'transparency': 'opaque',  # CHANGED: Mark as 'opaque' so it blocks time
                'colorId': '2',  # Sage green color
                'reminders': {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'email', 'minutes': 24 * 60},  # 1 day before
                        {'method': 'popup', 'minutes': 30},  # 30 min before
                    ],
                },
            }
            
            created_event = self.service.events().insert(
                calendarId=self.calendar_id,
                body=event
            ).execute()
            
            return {
                'success': True,
                'event_id': created_event['id'],
                'event_link': created_event.get('htmlLink', ''),
                'start_time': slot['start'],
                'end_time': slot['end']
            }
            
        except Exception as e:
            print(f"Error creating booking: {e}")
            return {'success': False, 'error': str(e)}
    
    def check_conflict(self, start_time, end_time):
        """
        Check if there's a conflict in the given time range
        
        Args:
            start_time: ISO format datetime string
            end_time: ISO format datetime string
            
        Returns:
            Boolean indicating if there's a conflict
        """
        if not self.service:
            return False
        
        try:
            body = {
                "timeMin": start_time,
                "timeMax": end_time,
                "timeZone": TIMEZONE,
                "items": [{"id": self.calendar_id}]
            }
            
            freebusy = self.service.freebusy().query(body=body).execute()
            busy_times = freebusy['calendars'][self.calendar_id].get('busy', [])
            
            has_conflict = len(busy_times) > 0
            
            if has_conflict:
                print(f"⚠️ CONFLICT DETECTED for {start_time} to {end_time}")
                for busy in busy_times:
                    print(f"   Conflicts with: {busy['start']} to {busy['end']}")
            
            return has_conflict
            
        except Exception as e:
            print(f"Error checking conflict: {e}")
            return False
    
    def get_booking_by_id(self, event_id):
        """
        Retrieve a booking by event ID
        
        Args:
            event_id: Google Calendar event ID
            
        Returns:
            Event details or None
        """
        if not self.service:
            return None
        
        try:
            event = self.service.events().get(
                calendarId=self.calendar_id,
                eventId=event_id
            ).execute()
            return event
        except Exception as e:
            print(f"Error fetching booking: {e}")
            return None