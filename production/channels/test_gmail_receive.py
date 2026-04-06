"""
Test Gmail Email Receiving
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gmail_handler import GmailHandler

print("="*60)
print("Testing Gmail Email Receiving")
print("="*60)
print()

try:
    # Initialize Gmail handler (will use existing token)
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    gmail = GmailHandler(credentials_path)

    print("[OK] Gmail handler initialized")
    print()

    # Get authenticated email
    profile = gmail.service.users().getProfile(userId='me').execute()
    my_email = profile.get('emailAddress')
    print(f"Authenticated as: {my_email}")
    print()

    # Get recent unread messages
    print("Fetching recent unread messages...")
    messages = gmail.get_recent_messages(max_results=5, query='is:unread')

    if not messages:
        print("[INFO] No unread messages found")
        print()
        print("To test:")
        print(f"1. Send an email to {my_email}")
        print("2. Run this script again")
    else:
        print(f"[OK] Found {len(messages)} unread message(s)")
        print()

        # Parse and display each message
        for i, msg in enumerate(messages, 1):
            print(f"\n--- Message {i} ---")
            parsed = gmail.parse_email_message(msg['id'])

            if 'error' in parsed:
                print(f"[ERROR] Failed to parse: {parsed['error']}")
                continue

            print(f"From: {parsed['from']}")
            print(f"Subject: {parsed['subject']}")
            print(f"Snippet: {parsed['snippet']}")
            print(f"Body preview: {parsed['body'][:200]}...")
            print(f"Message ID: {parsed['message_id']}")
            print(f"Thread ID: {parsed['thread_id']}")

    print()
    print("="*60)
    print("[SUCCESS] Email receiving test complete!")
    print("="*60)

except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()
