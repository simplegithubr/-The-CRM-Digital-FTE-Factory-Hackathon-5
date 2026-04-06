# Testing Checklist - TechFlow Customer Success Agent

## ✅ Pre-Testing Setup

### 1. Check Python Installation
```bash
python --version
# Should be 3.10 or higher
```

### 2. Get OpenAI API Key
- Visit: https://platform.openai.com/api-keys
- Create new API key
- Copy it (starts with sk-)

---

## 🧪 Test 1: Agent Intelligence (5 minutes)

### Setup
```bash
cd production
pip install openai pydantic python-dotenv
```

### Set API Key
```bash
export OPENAI_API_KEY=sk-your-key-here
```

### Run Test
```bash
python test_agent_simple.py
```

### ✅ Success Criteria
- Agent initializes without errors
- All 3 test cases run successfully
- Responses are channel-appropriate
- Knowledge base search works

---

## 🧪 Test 2: Frontend Form (2 minutes)

### Open Browser
http://localhost:3000

### Test Steps
1. Fill out form
2. Submit
3. Check for success message with ticket number

### ✅ Success Criteria
- Form loads without errors
- Submit works
- Success message appears

---

## 🧪 Test 3: Different Query Types

Try these queries in test_agent_simple.py:
- "How do I export time tracking data?"
- "My Slack integration is not syncing"
- "What's the cost of the Enterprise plan?"

### ✅ Success Criteria
- Agent provides relevant answers
- Creates tickets when appropriate
- Suggests escalation for complex issues

---

## 🐛 Troubleshooting

### Issue: "No module named 'openai'"
```bash
pip install openai
```

### Issue: "Invalid API key"
- Check API key is correct
- Ensure it starts with "sk-"

### Issue: "No module named 'agent'"
- Make sure you're in production directory
- Run: `cd production && python test_agent_simple.py`

---

## ✅ Success Summary

If all tests pass, you have:
- ✅ Working AI Customer Success Agent
- ✅ Multi-channel support
- ✅ Intelligent responses
- ✅ Production-ready architecture

**Congratulations!** 🎉
