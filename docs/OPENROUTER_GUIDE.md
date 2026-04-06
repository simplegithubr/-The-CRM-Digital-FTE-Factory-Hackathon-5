# OpenRouter Setup Guide

## ✅ OpenRouter API Key Ready

Aapki OpenRouter API key already configured hai!

**API Key:** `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`

---

## 🚀 Quick Test (2 minutes)

### Step 1: Install Dependencies

```bash
cd production
pip install openai pydantic python-dotenv
```

### Step 2: Run Test

```bash
python test_agent_openrouter.py
```

**That's it!** API key already configured hai test script mein.

---

## 📝 What's Different from OpenAI

### OpenAI Version:
- Uses OpenAI API directly
- Requires paid OpenAI API key
- File: `test_agent_simple.py`

### OpenRouter Version:
- Uses OpenRouter API (routes to OpenAI models)
- Uses your OpenRouter key
- File: `test_agent_openrouter.py`
- **Already configured with your key!**

---

## 🧪 Expected Output

```
============================================================
TechFlow Customer Success Agent - OpenRouter Test
============================================================

Initializing agent with OpenRouter...
✓ Agent initialized

Test 1: Recurring Tasks Question
------------------------------------------------------------
Channel: email
Customer: Sarah Johnson (sarah@example.com)
Message: How do I create recurring tasks?

Agent Response:
Hi Sarah,

Great question! Here's how to set up recurring tasks:

1. Open any existing task
2. Click "Make Recurring" button
3. Choose frequency (Daily, Weekly, Monthly, Custom)
4. Click Save

Let me know if you need any help!

Best regards,
TechFlow Support Team

Tool calls made: 1
============================================================
```

---

## 📁 Files Created for OpenRouter

1. **production/agent/customer_success_agent_openrouter.py**
   - Modified agent class for OpenRouter
   - Uses `base_url="https://openrouter.ai/api/v1"`
   - Model: `openai/gpt-4o`

2. **production/test_agent_openrouter.py**
   - Test script with your API key
   - Ready to run immediately
   - Tests 3 scenarios (email, WhatsApp, webform)

---

## 🔧 How It Works

### OpenRouter Configuration:
```python
self.client = OpenAI(
    api_key="sk-or-v1-...",
    base_url="https://openrouter.ai/api/v1"
)
self.model = "openai/gpt-4o"
```

OpenRouter acts as a proxy:
- Your request → OpenRouter → OpenAI GPT-4o → Response
- You pay OpenRouter rates (usually cheaper)
- Same API interface as OpenAI

---

## 💰 Cost Comparison

### OpenAI Direct:
- GPT-4o: $5 per 1M input tokens
- Requires paid account

### OpenRouter:
- GPT-4o: ~$2.50 per 1M input tokens
- Pay-as-you-go
- No monthly commitment

**Your OpenRouter key is already set up!**

---

## 🚀 Run Test Now

```bash
cd production
python test_agent_openrouter.py
```

No environment variables needed - API key already in script!

---

## 🔄 Using in Other Files

Agar aap OpenRouter ko other files mein use karna chahte hain:

```python
from agent.customer_success_agent_openrouter import CustomerSuccessAgent

# Initialize with your key
agent = CustomerSuccessAgent(
    api_key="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"
)

# Use normally
result = agent.handle_customer_query(
    customer_email="test@example.com",
    customer_name="Test User",
    message="How do I create tasks?",
    channel="email"
)

print(result['response'])
```

---

## ✅ Ready to Test!

**Command:**
```bash
cd production
python test_agent_openrouter.py
```

**No setup needed - just run!** 🚀
