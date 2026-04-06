"""
Gmail Setup Script
Authenticate and test Gmail API access
"""

import os
import json
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
import pickle

# Gmail API scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly',
          'https://www.googleapis.com/auth/gmail.send',
          'https://www.googleapis.com/auth/gmail.modify']

def authenticate_gmail():
    """Authenticate with Gmail API"""
    creds = None
    token_file = 'token.pickle'
    
    # Check if token already exists
    if os.path.exists(token_file):
        with open(token_file, 'rb') as token:
            creds = pickle.load(token)
    
    # If no valid credentials, authenticate
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Use credentials file from parent directory
            creds_file = '../client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json'
            flow = InstalledAppFlow.from_client_secrets_file(creds_file, SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save credentials for next time
        with open(token_file, 'wb') as token:
            pickle.dump(creds, token)
    
    return creds

def test_gmail_access(creds):
    """Test Gmail API access"""
    try:
        service = build('gmail', 'v1', credentials=creds)
        
        # Get user profile
        profile = service.users().getProfile(userId='me').execute()
        print(f"\n[OK] Gmail authenticated successfully!")
        print(f"Email: {profile['emailAddress']}")
        print(f"Total messages: {profile['messagesTotal']}")
        
        # List recent messages
        print("\nRecent messages:")
        results = service.users().messages().list(userId='me', maxResults=5).execute()
        messages = results.get('messages', [])
        
        if not messages:
            print("No messages found.")
        else:
            for i, msg in enumerate(messages, 1):
                msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
                headers = msg_data['payload']['headers']
                subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'No Subject')
                from_email = next((h['value'] for h in headers if h['name'] == 'From'), 'Unknown')
                print(f"{i}. From: {from_email}")
                print(f"   Subject: {subject}")
                print()
        
        return service
        
    except Exception as e:
        print(f"[ERROR] Error accessing Gmail: {str(e)}")
        return None

if __name__ == "__main__":
    print("=" * 60)
    print("Gmail API Setup and Test")
    print("=" * 60)
    print("\nAuthenticating with Gmail...")
    print("(Browser window will open for authentication)")
    
    creds = authenticate_gmail()
    
    if creds:
        service = test_gmail_access(creds)
        if service:
            print("\n[OK] Gmail integration ready!")
            print("\nYou can now use Gmail API in your agent.")
    else:
        print("\n[ERROR] Gmail authentication failed.")
