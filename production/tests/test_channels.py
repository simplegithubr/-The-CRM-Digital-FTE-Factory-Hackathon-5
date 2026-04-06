"""
Test Channel Integrations (Gmail, WhatsApp)
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../channels'))

from channels.gmail_handler import GmailHandler
from channels.whatsapp_handler import WhatsAppHandler
from dotenv import load_dotenv

load_dotenv()

def test_gmail_initialization():
    """Test Gmail handler can be initialized"""
    print("Testing Gmail initialization...")
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    token_path = "E:/hk_5/production/channels/token.pickle"
    
    try:
        gmail = GmailHandler(credentials_path, token_path)
        assert gmail.service is not None
        print("✅ Gmail handler initialized")
        return True
    except Exception as e:
        print(f"❌ Gmail initialization failed: {e}")
        return False

def test_gmail_authentication():
    """Test Gmail authentication"""
    print("\nTesting Gmail authentication...")
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    token_path = "E:/hk_5/production/channels/token.pickle"
    
    try:
        gmail = GmailHandler(credentials_path, token_path)
        profile = gmail.service.users().getProfile(userId='me').execute()
        email = profile.get('emailAddress')
        assert email is not None
        print(f"✅ Authenticated as: {email}")
        return True
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return False

def test_gmail_message_parsing():
    """Test Gmail message parsing"""
    print("\nTesting Gmail message parsing...")
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    token_path = "E:/hk_5/production/channels/token.pickle"
    
    try:
        gmail = GmailHandler(credentials_path, token_path)
        messages = gmail.get_recent_messages(max_results=1, query='')
        
        if messages:
            parsed = gmail.parse_email_message(messages[0]['id'])
            assert 'from' in parsed
            assert 'subject' in parsed
            assert 'body' in parsed
            print(f"✅ Message parsing works")
            print(f"   From: {parsed.get('from', 'N/A')}")
            print(f"   Subject: {parsed.get('subject', 'N/A')[:50]}...")
            return True
        else:
            print("⚠️  No messages to test parsing")
            return True
    except Exception as e:
        print(f"❌ Message parsing failed: {e}")
        return False

def test_whatsapp_initialization():
    """Test WhatsApp handler initialization"""
    print("\nTesting WhatsApp initialization...")
    
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")
    whatsapp_number = os.getenv("TWILIO_WHATSAPP_NUMBER")
    
    if not all([account_sid, auth_token, whatsapp_number]):
        print("⚠️  Twilio credentials not found, skipping WhatsApp tests")
        return True
    
    try:
        whatsapp = WhatsAppHandler(account_sid, auth_token, whatsapp_number)
        assert whatsapp.client is not None
        print("✅ WhatsApp handler initialized")
        return True
    except Exception as e:
        print(f"❌ WhatsApp initialization failed: {e}")
        return False

def test_whatsapp_message_formatting():
    """Test WhatsApp message formatting"""
    print("\nTesting WhatsApp message formatting...")
    
    account_sid = os.getenv("TWILIO_ACCOUNT_SID", "test")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN", "test")
    whatsapp_number = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+1234567890")
    
    try:
        whatsapp = WhatsAppHandler(account_sid, auth_token, whatsapp_number)
        
        # Test long message formatting
        long_message = "This is a very long message. " * 50
        formatted = whatsapp.format_response_for_whatsapp(long_message)
        
        assert len(formatted) <= 300
        print(f"✅ Message formatting works (reduced {len(long_message)} to {len(formatted)} chars)")
        return True
    except Exception as e:
        print(f"❌ Message formatting failed: {e}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("Channel Integration Tests")
    print("="*60)
    
    results = []
    
    # Gmail tests
    results.append(test_gmail_initialization())
    results.append(test_gmail_authentication())
    results.append(test_gmail_message_parsing())
    
    # WhatsApp tests
    results.append(test_whatsapp_initialization())
    results.append(test_whatsapp_message_formatting())
    
    print("\n" + "="*60)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All channel tests passed!")
    else:
        print(f"⚠️  {total - passed} test(s) failed")
    print("="*60)
