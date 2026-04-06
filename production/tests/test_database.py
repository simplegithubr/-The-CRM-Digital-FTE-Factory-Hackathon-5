"""
Test Database Functionality
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../database'))

from database.db_connection import DatabaseConnection, AgentQueries
from dotenv import load_dotenv

load_dotenv()

def test_database_connection():
    """Test database connection"""
    print("Testing database connection...")
    try:
        db = DatabaseConnection()
        conn = db.get_connection()
        assert conn is not None
        conn.close()
        print("✅ Database connection successful")
        return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        return False

def test_knowledge_base_query():
    """Test knowledge base query"""
    print("\nTesting knowledge base query...")
    try:
        db = DatabaseConnection()
        results = db.execute_query("SELECT COUNT(*) as count FROM knowledge_base")
        count = results[0]['count']
        print(f"✅ Knowledge base has {count} articles")
        return True
    except Exception as e:
        print(f"❌ Knowledge base query failed: {e}")
        return False

def test_knowledge_base_search():
    """Test knowledge base search"""
    print("\nTesting knowledge base search...")
    try:
        results = AgentQueries.search_knowledge_base("password", limit=3)
        print(f"✅ Search returned {len(results)} results")
        if results:
            print(f"   Top result: {results[0].get('title', 'N/A')}")
        return True
    except Exception as e:
        print(f"❌ Knowledge base search failed: {e}")
        return False

def test_customer_creation():
    """Test customer creation (via ticket)"""
    print("\nTesting customer creation...")
    try:
        import random
        test_email = f"test{random.randint(1000, 9999)}@example.com"
        
        result = AgentQueries.create_ticket(
            customer_email=test_email,
            subject="Test Ticket",
            description="This is a test ticket",
            priority="low",
            category="general",
            channel="test"
        )
        
        assert result is not None
        assert "ticket_number" in result
        print(f"✅ Ticket created: {result['ticket_number']}")
        return True
    except Exception as e:
        print(f"❌ Customer creation failed: {e}")
        return False

def test_customer_history():
    """Test customer history retrieval"""
    print("\nTesting customer history...")
    try:
        # Use a test email that might exist
        history = AgentQueries.get_customer_history("test@example.com", limit=5)
        print(f"✅ Retrieved {len(history)} conversation(s)")
        return True
    except Exception as e:
        print(f"❌ Customer history failed: {e}")
        return False

def test_ticket_count():
    """Test ticket count"""
    print("\nTesting ticket count...")
    try:
        db = DatabaseConnection()
        results = db.execute_query("SELECT COUNT(*) as count FROM tickets")
        count = results[0]['count']
        print(f"✅ Database has {count} tickets")
        return True
    except Exception as e:
        print(f"❌ Ticket count failed: {e}")
        return False

def test_channel_distribution():
    """Test channel distribution"""
    print("\nTesting channel distribution...")
    try:
        db = DatabaseConnection()
        results = db.execute_query("""
            SELECT channel, COUNT(*) as count 
            FROM tickets 
            GROUP BY channel 
            ORDER BY count DESC
        """)
        print("✅ Channel distribution:")
        for row in results:
            print(f"   {row['channel']}: {row['count']} tickets")
        return True
    except Exception as e:
        print(f"❌ Channel distribution failed: {e}")
        return False

if __name__ == "__main__":
    print("="*60)
    print("Database Tests")
    print("="*60)
    
    results = []
    
    results.append(test_database_connection())
    results.append(test_knowledge_base_query())
    results.append(test_knowledge_base_search())
    results.append(test_customer_creation())
    results.append(test_customer_history())
    results.append(test_ticket_count())
    results.append(test_channel_distribution())
    
    print("\n" + "="*60)
    passed = sum(results)
    total = len(results)
    print(f"Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All database tests passed!")
    else:
        print(f"⚠️  {total - passed} test(s) failed")
    print("="*60)
