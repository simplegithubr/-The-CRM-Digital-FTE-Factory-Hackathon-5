"""
Complete Test Suite - All Tests
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from database.db_connection import DatabaseConnection, AgentQueries
from dotenv import load_dotenv

load_dotenv()

def run_database_tests():
    """Run all database tests"""
    print("\n" + "="*60)
    print("DATABASE TESTS")
    print("="*60)
    
    passed = 0
    total = 0
    
    # Test 1: Connection
    total += 1
    try:
        db = DatabaseConnection()
        conn = db.get_connection()
        conn.close()
        print("[PASS] Database connection")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Database connection: {e}")
    
    # Test 2: Knowledge base count
    total += 1
    try:
        db = DatabaseConnection()
        results = db.execute_query("SELECT COUNT(*) as count FROM knowledge_base")
        count = results[0]['count']
        print(f"[PASS] Knowledge base query ({count} articles)")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Knowledge base query: {e}")
    
    # Test 3: Knowledge base search
    total += 1
    try:
        results = AgentQueries.search_knowledge_base("password", limit=3)
        print(f"[PASS] Knowledge base search ({len(results)} results)")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Knowledge base search: {e}")
    
    # Test 4: Ticket count
    total += 1
    try:
        db = DatabaseConnection()
        results = db.execute_query("SELECT COUNT(*) as count FROM tickets")
        count = results[0]['count']
        print(f"[PASS] Ticket count ({count} tickets)")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Ticket count: {e}")
    
    # Test 5: Channel distribution
    total += 1
    try:
        db = DatabaseConnection()
        results = db.execute_query("""
            SELECT channel, COUNT(*) as count 
            FROM tickets 
            GROUP BY channel 
            ORDER BY count DESC
        """)
        print(f"[PASS] Channel distribution ({len(results)} channels)")
        for row in results[:3]:
            print(f"       {row['channel']}: {row['count']} tickets")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Channel distribution: {e}")
    
    return passed, total

def run_channel_tests():
    """Run all channel tests"""
    print("\n" + "="*60)
    print("CHANNEL TESTS")
    print("="*60)
    
    passed = 0
    total = 0
    
    # Test 1: Gmail initialization
    total += 1
    try:
        from channels.gmail_handler import GmailHandler
        credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
        token_path = "E:/hk_5/production/channels/token.pickle"
        gmail = GmailHandler(credentials_path, token_path)
        print("[PASS] Gmail initialization")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Gmail initialization: {e}")
    
    # Test 2: Gmail authentication
    total += 1
    try:
        from channels.gmail_handler import GmailHandler
        credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
        token_path = "E:/hk_5/production/channels/token.pickle"
        gmail = GmailHandler(credentials_path, token_path)
        profile = gmail.service.users().getProfile(userId='me').execute()
        email = profile.get('emailAddress')
        print(f"[PASS] Gmail authentication ({email})")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Gmail authentication: {e}")
    
    # Test 3: WhatsApp initialization
    total += 1
    try:
        from channels.whatsapp_handler import WhatsAppHandler
        account_sid = os.getenv("TWILIO_ACCOUNT_SID", "test")
        auth_token = os.getenv("TWILIO_AUTH_TOKEN", "test")
        whatsapp_number = os.getenv("TWILIO_WHATSAPP_NUMBER", "whatsapp:+1234567890")
        whatsapp = WhatsAppHandler(account_sid, auth_token, whatsapp_number)
        print("[PASS] WhatsApp initialization")
        passed += 1
    except Exception as e:
        print(f"[FAIL] WhatsApp initialization: {e}")
    
    return passed, total

def run_agent_tests():
    """Run all agent tests"""
    print("\n" + "="*60)
    print("AGENT TESTS")
    print("="*60)
    
    passed = 0
    total = 0
    
    # Test 1: Agent initialization
    total += 1
    try:
        from agent.customer_success_agent_openrouter import CustomerSuccessAgent
        api_key = os.getenv("OPENROUTER_API_KEY")
        agent = CustomerSuccessAgent(api_key=api_key)
        print("[PASS] Agent initialization")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Agent initialization: {e}")
    
    # Test 2: Web form response
    total += 1
    try:
        from agent.customer_success_agent_openrouter import CustomerSuccessAgent
        api_key = os.getenv("OPENROUTER_API_KEY")
        agent = CustomerSuccessAgent(api_key=api_key)
        result = agent.handle_customer_query(
            customer_email="test@example.com",
            customer_name="Test User",
            message="How do I reset my password?",
            channel="webform",
            subject="Password Reset"
        )
        print(f"[PASS] Web form response ({len(result['response'])} chars)")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Web form response: {e}")
    
    # Test 3: Email response
    total += 1
    try:
        from agent.customer_success_agent_openrouter import CustomerSuccessAgent
        api_key = os.getenv("OPENROUTER_API_KEY")
        agent = CustomerSuccessAgent(api_key=api_key)
        result = agent.handle_customer_query(
            customer_email="test@example.com",
            customer_name="Test User",
            message="I need help with billing",
            channel="email",
            subject="Billing Question"
        )
        print(f"[PASS] Email response ({len(result['response'])} chars)")
        passed += 1
    except Exception as e:
        print(f"[FAIL] Email response: {e}")
    
    return passed, total

if __name__ == "__main__":
    print("="*60)
    print("MULTI-CHANNEL CUSTOMER SUCCESS AGENT")
    print("COMPLETE TEST SUITE")
    print("="*60)
    
    total_passed = 0
    total_tests = 0
    
    # Run all test suites
    db_passed, db_total = run_database_tests()
    total_passed += db_passed
    total_tests += db_total
    
    ch_passed, ch_total = run_channel_tests()
    total_passed += ch_passed
    total_tests += ch_total
    
    ag_passed, ag_total = run_agent_tests()
    total_passed += ag_passed
    total_tests += ag_total
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    print(f"Database Tests: {db_passed}/{db_total} passed")
    print(f"Channel Tests:  {ch_passed}/{ch_total} passed")
    print(f"Agent Tests:    {ag_passed}/{ag_total} passed")
    print("-"*60)
    print(f"TOTAL:          {total_passed}/{total_tests} passed")
    
    if total_passed == total_tests:
        print("\n[SUCCESS] All tests passed!")
    else:
        print(f"\n[WARNING] {total_tests - total_passed} test(s) failed")
    
    print("="*60)
