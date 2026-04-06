"""
Test Gmail Email Sending
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gmail_handler import GmailHandler

print("="*60)
print("Testing Gmail Email Sending")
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

    # Send test email to yourself
    print("Sending test email...")
    result = gmail.send_email(
        to=my_email,
        subject="TechFlow Support - Test Email",
        body="""Hello!

This is a test email from TechFlow Customer Success Agent.

If you're receiving this, Gmail integration is working correctly!

Best regards,
TechFlow Support Team
"""
    )

    print()
    if result['status'] == 'sent':
        print("="*60)
        print("[SUCCESS] Test email sent!")
        print("="*60)
        print(f"Message ID: {result['message_id']}")
        print(f"Sent to: {result['to']}")
        print()
        print("Check your Gmail inbox to verify!")
    else:
        print("[ERROR] Failed to send email")
        print(f"Error: {result.get('error')}")

except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()
