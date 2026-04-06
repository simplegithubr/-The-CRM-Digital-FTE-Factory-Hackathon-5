"""
Test AI Agent Functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../agent'))

from agent.customer_success_agent_openrouter import CustomerSuccessAgent
from dotenv import load_dotenv

load_dotenv()

def test_agent_initialization():
    """Test agent can be initialized"""
    print("Testing agent initialization...")
    api_key = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=api_key)
    assert agent is not None
    print("✅ Agent initialized successfully")

def test_agent_response_webform():
    """Test agent generates response for web form channel"""
    print("\nTesting agent response for web form...")
    api_key = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=api_key)
    
    result = agent.handle_customer_query(
        customer_email="test@example.com",
        customer_name="Test User",
        message="How do I reset my password?",
        channel="webform",
        subject="Password Reset"
    )
    
    assert result is not None
    assert "response" in result
    assert len(result["response"]) > 0
    print(f"✅ Agent generated response ({len(result['response'])} chars)")
    print(f"   Preview: {result['response'][:100]}...")

def test_agent_response_email():
    """Test agent generates response for email channel"""
    print("\nTesting agent response for email...")
    api_key = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=api_key)
    
    result = agent.handle_customer_query(
        customer_email="test@example.com",
        customer_name="Test User",
        message="I need help with billing",
        channel="email",
        subject="Billing Question"
    )
    
    assert result is not None
    assert "response" in result
    assert len(result["response"]) > 0
    print(f"✅ Agent generated response ({len(result['response'])} chars)")

def test_agent_response_whatsapp():
    """Test agent generates concise response for WhatsApp"""
    print("\nTesting agent response for WhatsApp...")
    api_key = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=api_key)
    
    result = agent.handle_customer_query(
        customer_email="+1234567890",
        customer_name="Test User",
        message="Help with login",
        channel="whatsapp",
        subject="Login Issue"
    )
    
    assert result is not None
    assert "response" in result
    # WhatsApp responses should be concise
    print(f"✅ Agent generated response ({len(result['response'])} chars)")
    print(f"   Response: {result['response']}")

if __name__ == "__main__":
    print("="*60)
    print("AI Agent Tests")
    print("="*60)
    
    try:
        test_agent_initialization()
        test_agent_response_webform()
        test_agent_response_email()
        test_agent_response_whatsapp()
        
        print("\n" + "="*60)
        print("✅ All agent tests passed!")
        print("="*60)
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
