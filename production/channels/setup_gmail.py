"""
Gmail Authentication Setup
Run this script to authenticate with Gmail API
"""

import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from gmail_handler import GmailHandler

print("="*60)
print("Gmail Authentication Setup")
print("="*60)
print()
print("A browser window will open.")
print("Please:")
print("1. Login with your Google account")
print("2. Click 'Allow' to grant Gmail permissions")
print("3. Wait for confirmation")
print()
print("Starting authentication...")
print("="*60)
print()

try:
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"

    gmail = GmailHandler(credentials_path)

    print()
    print("="*60)
    print("[SUCCESS] Gmail authentication complete!")
    print("="*60)
    print()
    print("Token saved to: token.pickle")
    print("You can now send and receive emails via Gmail API.")
    print()

    # Test: Try to get profile info
    print("Testing connection...")
    profile = gmail.service.users().getProfile(userId='me').execute()
    print(f"Authenticated as: {profile.get('emailAddress')}")
    print()
    print("[OK] Gmail integration ready!")

except Exception as e:
    print()
    print("="*60)
    print("[ERROR] Authentication failed")
    print("="*60)
    print(f"Error: {e}")
    print()
    import traceback
    traceback.print_exc()
