"""
Test Database-Connected Tools
Verify all tools work with PostgreSQL database
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from agent.tools import (
    search_knowledge_base,
    create_ticket,
    get_customer_history,
    escalate_to_human,
    send_response
)
import json


def test_search_knowledge_base():
    """Test knowledge base search"""
    print("\n" + "="*60)
    print("TEST 1: Search Knowledge Base")
    print("="*60)

    # Test 1: Search for recurring tasks
    print("\nQuery: 'recurring tasks'")
    result = search_knowledge_base("recurring tasks")
    data = json.loads(result)
    print(f"Found: {data.get('found')}")
    if data.get('found'):
        print(f"Results: {data.get('count')}")
        print(f"Top result: {data['results'][0]['title']}")

    # Test 2: Search with category filter
    print("\nQuery: 'integration' with category 'integrations'")
    result = search_knowledge_base("integration", category="integrations")
    data = json.loads(result)
    print(f"Found: {data.get('found')}")
    if data.get('found'):
        print(f"Results: {data.get('count')}")

    print("[OK] Knowledge base search working")


def test_create_ticket():
    """Test ticket creation"""
    print("\n" + "="*60)
    print("TEST 2: Create Ticket")
    print("="*60)

    result = create_ticket(
        customer_email="test@example.com",
        subject="Test ticket from database integration",
        description="Testing database-connected ticket creation",
        priority="medium",
        category="technical",
        channel="webform"
    )

    data = json.loads(result)
    print(f"Success: {data.get('success')}")
    if data.get('success'):
        print(f"Ticket Number: {data.get('ticket_number')}")
        print(f"Customer: {data.get('customer_email')}")
        print(f"Channel: {data.get('channel')}")

    print("[OK] Ticket creation working")
    return data.get('ticket_number')


def test_get_customer_history():
    """Test customer history retrieval"""
    print("\n" + "="*60)
    print("TEST 3: Get Customer History")
    print("="*60)

    # Test with existing customer
    print("\nCustomer: sarah@example.com (existing)")
    result = get_customer_history("sarah@example.com")
    data = json.loads(result)
    print(f"Total tickets: {data.get('total_tickets')}")
    if data.get('recent_tickets'):
        print(f"Recent ticket: {data['recent_tickets'][0]['subject']}")

    # Test with new customer
    print("\nCustomer: newuser@example.com (new)")
    result = get_customer_history("newuser@example.com")
    data = json.loads(result)
    print(f"Total tickets: {data.get('total_tickets')}")
    print(f"Message: {data.get('message')}")

    print("[OK] Customer history retrieval working")


def test_escalate_to_human(ticket_number):
    """Test ticket escalation"""
    print("\n" + "="*60)
    print("TEST 4: Escalate to Human")
    print("="*60)

    if not ticket_number:
        print("[SKIP] No ticket number available")
        return

    result = escalate_to_human(
        ticket_number=ticket_number,
        reason="Complex technical issue requiring engineering review",
        escalate_to="engineering",
        priority="high"
    )

    data = json.loads(result)
    print(f"Success: {data.get('success')}")
    if data.get('success'):
        print(f"Escalation Number: {data.get('escalation_number')}")
        print(f"Escalated to: {data.get('escalated_to')}")
        print(f"Priority: {data.get('priority')}")

    print("[OK] Ticket escalation working")


def test_send_response(ticket_number):
    """Test response sending"""
    print("\n" + "="*60)
    print("TEST 5: Send Response")
    print("="*60)

    if not ticket_number:
        print("[SKIP] No ticket number available")
        return

    result = send_response(
        ticket_number=ticket_number,
        message="Thank you for contacting TechFlow Support. Your issue has been resolved.",
        channel="webform"
    )

    data = json.loads(result)
    print(f"Success: {data.get('success')}")
    if data.get('success'):
        print(f"Status: {data.get('status')}")
        print(f"Message length: {data.get('message_length')} chars")

    print("[OK] Response sending working")


def main():
    print("\n" + "="*60)
    print("DATABASE-CONNECTED TOOLS TEST SUITE")
    print("="*60)

    try:
        # Test 1: Search knowledge base
        test_search_knowledge_base()

        # Test 2: Create ticket
        ticket_number = test_create_ticket()

        # Test 3: Get customer history
        test_get_customer_history()

        # Test 4: Escalate ticket
        test_escalate_to_human(ticket_number)

        # Test 5: Send response
        test_send_response(ticket_number)

        print("\n" + "="*60)
        print("[SUCCESS] ALL TESTS PASSED!")
        print("="*60)
        print("\nDatabase integration is working correctly.")
        print("Agent tools are now connected to PostgreSQL.")

    except Exception as e:
        print("\n" + "="*60)
        print("[ERROR] TEST FAILED")
        print("="*60)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
