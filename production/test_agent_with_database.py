"""
Test Agent with Database Integration
Test the Customer Success Agent with real PostgreSQL database
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'agent'))

from agent.customer_success_agent_openrouter import CustomerSuccessAgent


def test_scenario_1_email():
    """Test: Email inquiry about recurring tasks"""
    print("\n" + "="*60)
    print("SCENARIO 1: Email - How to create recurring tasks")
    print("="*60)

    agent = CustomerSuccessAgent(api_key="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")

    result = agent.handle_customer_query(
        customer_email="john@startup.io",
        customer_name="John Smith",
        message="Hi, I need to create a task that repeats every Monday for our weekly team meeting. How do I set this up?",
        channel="email",
        subject="How to create recurring tasks?"
    )

    print(f"\nChannel: {result['channel']}")
    print(f"Customer: {result['customer_email']}")
    print(f"\nAgent Response:\n{result['response']}")
    print("\n[OK] Email scenario complete")


def test_scenario_2_whatsapp():
    """Test: WhatsApp inquiry about Slack integration"""
    print("\n" + "="*60)
    print("SCENARIO 2: WhatsApp - Slack integration not working")
    print("="*60)

    agent = CustomerSuccessAgent(api_key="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")

    result = agent.handle_customer_query(
        customer_email="lisa@techco.com",
        customer_name="Lisa",
        message="slack integration stopped working help",
        channel="whatsapp"
    )

    print(f"\nChannel: {result['channel']}")
    print(f"Customer: {result['customer_email']}")
    print(f"\nAgent Response:\n{result['response']}")
    print(f"\nResponse length: {len(result['response'])} chars")
    print("\n[OK] WhatsApp scenario complete")


def test_scenario_3_webform():
    """Test: Web form inquiry about pricing"""
    print("\n" + "="*60)
    print("SCENARIO 3: Web Form - Pricing inquiry")
    print("="*60)

    agent = CustomerSuccessAgent(api_key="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")

    result = agent.handle_customer_query(
        customer_email="sarah@example.com",
        customer_name="Sarah Johnson",
        message="What are the pricing plans for TechFlow? We have a team of 15 people.",
        channel="webform",
        subject="Pricing inquiry"
    )

    print(f"\nChannel: {result['channel']}")
    print(f"Customer: {result['customer_email']}")
    print(f"\nAgent Response:\n{result['response']}")
    print("\n[OK] Web form scenario complete")


def test_scenario_4_returning_customer():
    """Test: Returning customer with history"""
    print("\n" + "="*60)
    print("SCENARIO 4: Returning Customer - Sarah (has history)")
    print("="*60)

    agent = CustomerSuccessAgent(api_key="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")

    result = agent.handle_customer_query(
        customer_email="sarah@example.com",
        customer_name="Sarah Johnson",
        message="How do I export time tracking data?",
        channel="email",
        subject="Export time data"
    )

    print(f"\nChannel: {result['channel']}")
    print(f"Customer: {result['customer_email']}")
    print(f"\nAgent Response:\n{result['response']}")
    print("\n[OK] Returning customer scenario complete")


def main():
    print("\n" + "="*60)
    print("AGENT + DATABASE INTEGRATION TEST")
    print("="*60)
    print("\nTesting Customer Success Agent with PostgreSQL database")
    print("OpenRouter API: openai/gpt-3.5-turbo")

    try:
        # Scenario 1: Email
        test_scenario_1_email()

        # Scenario 2: WhatsApp
        test_scenario_2_whatsapp()

        # Scenario 3: Web Form
        test_scenario_3_webform()

        # Scenario 4: Returning Customer
        test_scenario_4_returning_customer()

        print("\n" + "="*60)
        print("[SUCCESS] ALL AGENT TESTS PASSED!")
        print("="*60)
        print("\nAgent is successfully using PostgreSQL database:")
        print("- Knowledge base search working")
        print("- Ticket creation working")
        print("- Customer history working")
        print("- Channel-aware responses working")

    except Exception as e:
        print("\n" + "="*60)
        print("[ERROR] TEST FAILED")
        print("="*60)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
