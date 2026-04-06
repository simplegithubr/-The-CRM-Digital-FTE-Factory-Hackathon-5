"""
Simple Agent Test Script
Test the Customer Success Agent locally without database/Kafka
"""

import os
import sys

# Set OpenAI API key (replace with your key)
os.environ["OPENAI_API_KEY"] = "your-api-key-here"

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agent.customer_success_agent import CustomerSuccessAgent


def test_agent():
    """Test the agent with sample queries"""
    
    print("=" * 60)
    print("TechFlow Customer Success Agent - Simple Test")
    print("=" * 60)
    print()
    
    # Initialize agent
    print("Initializing agent...")
    agent = CustomerSuccessAgent()
    print("✓ Agent initialized")
    print()
    
    # Test queries
    test_cases = [
        {
            "name": "Recurring Tasks Question",
            "customer_email": "sarah@example.com",
            "customer_name": "Sarah Johnson",
            "message": "How do I create recurring tasks?",
            "channel": "email",
            "subject": "Question about recurring tasks"
        },
        {
            "name": "Timer Issue",
            "customer_email": "mike@example.com",
            "customer_name": "Mike Chen",
            "message": "my timer isn't working. i click start but nothing happens",
            "channel": "whatsapp"
        },
        {
            "name": "Pricing Question",
            "customer_email": "emily@example.com",
            "customer_name": "Emily Rodriguez",
            "message": "What would the Enterprise plan cost for a team of 50?",
            "channel": "webform",
            "subject": "Enterprise pricing inquiry"
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test {i}: {test_case['name']}")
        print("-" * 60)
        print(f"Channel: {test_case['channel']}")
        print(f"Customer: {test_case['customer_name']} ({test_case['customer_email']})")
        print(f"Message: {test_case['message']}")
        print()
        
        try:
            # Handle query
            result = agent.handle_customer_query(
                customer_email=test_case['customer_email'],
                customer_name=test_case['customer_name'],
                message=test_case['message'],
                channel=test_case['channel'],
                subject=test_case.get('subject')
            )
            
            print("Agent Response:")
            print(result['response'])
            print()
            print(f"Tool calls made: {result.get('tool_calls_made', 0)}")
            print()
            
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            print()
        
        print("=" * 60)
        print()
    
    print("Test completed!")


if __name__ == "__main__":
    # Check if API key is set
    if os.environ.get("OPENAI_API_KEY") == "your-api-key-here":
        print("ERROR: Please set your OpenAI API key in the script")
        print("Edit test_agent_simple.py and replace 'your-api-key-here' with your actual API key")
        sys.exit(1)
    
    test_agent()
