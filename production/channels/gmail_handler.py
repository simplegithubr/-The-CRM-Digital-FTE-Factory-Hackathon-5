"""
Gmail Integration Handler
Handles Gmail API authentication, sending, and receiving emails
"""

import os
import base64
import pickle
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from typing import Optional, Dict, List

# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.send',
          'https://www.googleapis.com/auth/gmail.readonly',
          'https://www.googleapis.com/auth/gmail.modify']

class GmailHandler:
    """Gmail API handler for sending and receiving emails"""

    def __init__(self, credentials_file: str, token_file: str = 'token.pickle'):
        self.credentials_file = credentials_file
        self.token_file = token_file
        self.service = None
        self.authenticate()

    def authenticate(self):
        """Authenticate with Gmail API"""
        creds = None

        # Load existing token if available
        if os.path.exists(self.token_file):
            with open(self.token_file, 'rb') as token:
                creds = pickle.load(token)

        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                creds.refresh(Request())
            else:
                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_file, SCOPES)
                creds = flow.run_local_server(port=0)

            # Save credentials for next run
            with open(self.token_file, 'wb') as token:
                pickle.dump(creds, token)

        # Build Gmail service
        self.service = build('gmail', 'v1', credentials=creds)
        print("[Gmail] Authentication successful")

    def send_email(self, to: str, subject: str, body: str) -> Dict:
        """Send an email via Gmail API"""
        try:
            message = MIMEText(body)
            message['To'] = to
            message['Subject'] = subject

            raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')

            send_message = self.service.users().messages().send(
                userId='me',
                body={'raw': raw_message}
            ).execute()

            print(f"[Gmail] Email sent to {to}, Message ID: {send_message['id']}")

            return {
                'status': 'sent',
                'message_id': send_message['id'],
                'to': to
            }

        except HttpError as error:
            print(f"[Gmail] Error sending email: {error}")
            return {'status': 'error', 'error': str(error)}

    def get_recent_messages(self, max_results: int = 10, query: str = 'is:unread') -> List[Dict]:
        """Get recent messages from Gmail"""
        try:
            results = self.service.users().messages().list(
                userId='me',
                maxResults=max_results,
                q=query
            ).execute()

            messages = results.get('messages', [])
            return messages

        except HttpError as error:
            print(f"[Gmail] Error fetching messages: {error}")
            return []

    def parse_email_message(self, message_id: str) -> Dict:
        """Parse email message and extract details"""
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=message_id,
                format='full'
            ).execute()

            headers = message['payload']['headers']
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
            from_email = next((h['value'] for h in headers if h['name'].lower() == 'from'), '')
            to_email = next((h['value'] for h in headers if h['name'].lower() == 'to'), '')

            # Extract email address from "Name <email@example.com>" format
            import re
            from_match = re.search(r'<(.+?)>', from_email)
            if from_match:
                from_email = from_match.group(1)
            else:
                # If no angle brackets, use the whole string
                from_email = from_email.strip()

            # Get message body
            body = ''
            if 'parts' in message['payload']:
                for part in message['payload']['parts']:
                    if part['mimeType'] == 'text/plain':
                        if 'data' in part['body']:
                            body = base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                            break
            elif 'body' in message['payload'] and 'data' in message['payload']['body']:
                body = base64.urlsafe_b64decode(message['payload']['body']['data']).decode('utf-8')

            return {
                'message_id': message_id,
                'thread_id': message.get('threadId'),
                'from': from_email,
                'to': to_email,
                'subject': subject,
                'body': body.strip(),
                'snippet': message.get('snippet', ''),
                'timestamp': message.get('internalDate')
            }

        except Exception as e:
            print(f"[Gmail] Error parsing message: {e}")
            return {'error': str(e)}

    def mark_as_read(self, message_id: str) -> bool:
        """Mark a message as read"""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            return True
        except Exception as e:
            print(f"[Gmail] Error marking as read: {e}")
            return False

    def reply_to_message(self, message_id: str, thread_id: str, to: str, subject: str, body: str) -> Dict:
        """Reply to an existing email thread"""
        try:
            message = MIMEText(body)
            message['to'] = to
            message['subject'] = subject
            message['In-Reply-To'] = message_id
            message['References'] = message_id

            raw_message = base64.urlsafe_b64encode(message.as_bytes()).decode('utf-8')

            result = self.service.users().messages().send(
                userId='me',
                body={
                    'raw': raw_message,
                    'threadId': thread_id
                }
            ).execute()

            return {
                'status': 'sent',
                'message_id': result['id'],
                'thread_id': result['threadId']
            }

        except Exception as e:
            return {
                'status': 'error',
                'error': str(e)
            }
