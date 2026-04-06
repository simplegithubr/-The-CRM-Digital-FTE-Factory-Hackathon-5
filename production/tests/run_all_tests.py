"""
Run All Tests - Complete Test Suite
"""

import sys
import os

# Set UTF-8 encoding for output
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

print("="*60)
print("MULTI-CHANNEL CUSTOMER SUCCESS AGENT - TEST SUITE")
print("="*60)
print()

# Test 1: Database Tests
print("[1/3] Running Database Tests...")
print("-"*60)
try:
    from tests import test_database
    import importlib
    importlib.reload(test_database)
    print()
except Exception as e:
    print(f"[FAIL] Database tests failed: {e}")
    print()

# Test 2: Channel Tests
print("[2/3] Running Channel Tests...")
print("-"*60)
try:
    from tests import test_channels
    import importlib
    importlib.reload(test_channels)
    print()
except Exception as e:
    print(f"[FAIL] Channel tests failed: {e}")
    print()

# Test 3: Agent Tests
print("[3/3] Running Agent Tests...")
print("-"*60)
try:
    from tests import test_agent
    import importlib
    importlib.reload(test_agent)
    print()
except Exception as e:
    print(f"[FAIL] Agent tests failed: {e}")
    print()

print("="*60)
print("TEST SUITE COMPLETE")
print("="*60)
