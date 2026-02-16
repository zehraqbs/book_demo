from google.oauth2 import service_account
from googleapiclient.discovery import build
from datetime import datetime
from config import SERVICE_ACCOUNT_FILE, SCOPES

class ContactStorage:
    """Store contact information in Google Sheets"""
    
    def __init__(self, spreadsheet_id):
        """Initialize Google Sheets service"""
        try:
            # Add Sheets scope to existing calendar scopes
            scopes = SCOPES + ['https://www.googleapis.com/auth/spreadsheets']
            credentials = service_account.Credentials.from_service_account_file(
                SERVICE_ACCOUNT_FILE, scopes=scopes
            )
            self.service = build('sheets', 'v4', credentials=credentials)
            self.spreadsheet_id = spreadsheet_id
            self._ensure_headers()
        except Exception as e:
            print(f"Error initializing contact storage: {e}")
            self.service = None
    
    def _ensure_headers(self):
        """Ensure the sheet has proper headers"""
        if not self.service:
            return
        
        try:
            # Try to read first row
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range='Sheet1!A1:I1'
            ).execute()
            
            values = result.get('values', [])
            
            # If no headers, create them
            if not values:
                headers = [
                    'Timestamp',
                    'Name', 
                    'Email',
                    'Company',
                    'Service Interest',
                    'Requirement',
                    'Status',
                    'Booking ID',
                    'Source'
                ]
                
                body = {'values': [headers]}
                self.service.spreadsheets().values().update(
                    spreadsheetId=self.spreadsheet_id,
                    range='Sheet1!A1:I1',
                    valueInputOption='RAW',
                    body=body
                ).execute()
                
                print("✅ Headers created in Google Sheet")
        except Exception as e:
            print(f"Note: Could not verify headers: {e}")
    
    def save_contact(self, contact_data):
        """
        Save contact information to Google Sheet
        
        Args:
            contact_data: Dictionary with keys: name, email, company, 
                         requirement, service_interest, status, booking_id, source
                         
        Returns:
            Dict with success status
        """
        if not self.service:
            return {'success': False, 'error': 'Storage service not initialized'}
        
        try:
            # Check if contact already exists (by email)
            email = contact_data.get('email', '')
            if email:
                existing_row = self._find_contact_by_email(email)
                if existing_row:
                    # Update existing contact
                    return self._update_contact(existing_row, contact_data)
            
            # Prepare row data
            row = [
                datetime.now().strftime('%Y-%m-%d %H:%M:%S'),  # Timestamp
                contact_data.get('name', ''),
                contact_data.get('email', ''),
                contact_data.get('company', 'Not provided'),
                contact_data.get('service_interest', 'General inquiry'),
                contact_data.get('requirement', 'Not provided'),
                contact_data.get('status', 'Lead'),  # Lead, Interested, Booked, etc.
                contact_data.get('booking_id', ''),
                contact_data.get('source', 'Chatbot')
            ]
            
            # Append to sheet
            body = {'values': [row]}
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.spreadsheet_id,
                range='Sheet1!A:I',
                valueInputOption='RAW',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            print(f"✅ Contact saved: {contact_data.get('name')} ({contact_data.get('email')})")
            
            return {
                'success': True,
                'updated_range': result.get('updates', {}).get('updatedRange'),
                'action': 'created'
            }
            
        except Exception as e:
            print(f"❌ Error saving contact: {e}")
            import traceback
            traceback.print_exc()
            return {'success': False, 'error': str(e)}
    
    def _find_contact_by_email(self, email):
        """Find existing contact by email"""
        if not self.service or not email:
            return None
        
        try:
            # Get all data from column C (email column)
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range='Sheet1!C:C'
            ).execute()
            
            values = result.get('values', [])
            
            # Search for email (skip header row)
            for idx, row in enumerate(values[1:], start=2):  # Start from row 2
                if row and row[0].lower() == email.lower():
                    return idx  # Return row number
            
            return None
            
        except Exception as e:
            print(f"Error finding contact: {e}")
            return None
    
    def _update_contact(self, row_number, contact_data):
        """Update existing contact"""
        try:
            # Prepare update data (only update specific columns, not timestamp/source)
            updates = []
            
            # Update name if provided
            if contact_data.get('name'):
                updates.append({
                    'range': f'Sheet1!B{row_number}',
                    'values': [[contact_data['name']]]
                })
            
            # Update company if provided and not default
            if contact_data.get('company') and contact_data['company'] != 'Not provided':
                updates.append({
                    'range': f'Sheet1!D{row_number}',
                    'values': [[contact_data['company']]]
                })
            
            # Update service interest if provided
            if contact_data.get('service_interest'):
                updates.append({
                    'range': f'Sheet1!E{row_number}',
                    'values': [[contact_data['service_interest']]]
                })
            
            # Update requirement if provided and not default
            if contact_data.get('requirement') and contact_data['requirement'] != 'Not provided':
                updates.append({
                    'range': f'Sheet1!F{row_number}',
                    'values': [[contact_data['requirement']]]
                })
            
            # Always update status if provided
            if contact_data.get('status'):
                updates.append({
                    'range': f'Sheet1!G{row_number}',
                    'values': [[contact_data['status']]]
                })
            
            # Update booking ID if provided
            if contact_data.get('booking_id'):
                updates.append({
                    'range': f'Sheet1!H{row_number}',
                    'values': [[contact_data['booking_id']]]
                })
            
            # Update last modified timestamp
            updates.append({
                'range': f'Sheet1!A{row_number}',
                'values': [[datetime.now().strftime('%Y-%m-%d %H:%M:%S')]]
            })
            
            # Batch update
            body = {'data': updates, 'valueInputOption': 'RAW'}
            
            result = self.service.spreadsheets().values().batchUpdate(
                spreadsheetId=self.spreadsheet_id,
                body=body
            ).execute()
            
            print(f"✅ Contact updated: {contact_data.get('email')} (row {row_number})")
            
            return {
                'success': True,
                'updated_cells': result.get('totalUpdatedCells', 0),
                'action': 'updated'
            }
            
        except Exception as e:
            print(f"❌ Error updating contact: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_contact_by_email(self, email):
        """Retrieve contact information by email"""
        if not self.service or not email:
            return None
        
        try:
            row_number = self._find_contact_by_email(email)
            if not row_number:
                return None
            
            # Get the entire row
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range=f'Sheet1!A{row_number}:I{row_number}'
            ).execute()
            
            values = result.get('values', [[]])[0]
            
            if not values:
                return None
            
            # Map to dictionary
            contact = {
                'timestamp': values[0] if len(values) > 0 else '',
                'name': values[1] if len(values) > 1 else '',
                'email': values[2] if len(values) > 2 else '',
                'company': values[3] if len(values) > 3 else '',
                'service_interest': values[4] if len(values) > 4 else '',
                'requirement': values[5] if len(values) > 5 else '',
                'status': values[6] if len(values) > 6 else '',
                'booking_id': values[7] if len(values) > 7 else '',
                'source': values[8] if len(values) > 8 else ''
            }
            
            return contact
            
        except Exception as e:
            print(f"Error retrieving contact: {e}")
            return None