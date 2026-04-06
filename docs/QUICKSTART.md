# 🚀 Quick Start Guide - Hackathon 5

## Abhi Shuru Karo (Start Right Now)

Yeh guide aapko 30 minutes mein hackathon start karne mein madad karega.

---

## Step 1: Project Setup (5 minutes)

```bash
# Navigate to your project directory
cd E:\hk_5

# Create complete folder structure
mkdir -p context
mkdir -p specs
mkdir -p production/agent
mkdir -p production/channels
mkdir -p production/workers
mkdir -p production/api
mkdir -p production/database
mkdir -p production/web-form
mkdir -p production/tests
mkdir -p production/k8s

# Verify structure
ls -la
```

**Expected output:**
```
context/
specs/
production/
  agent/
  channels/
  workers/
  api/
  database/
  web-form/
  tests/
  k8s/
CLAUDE.md
WORKFLOW.md
```

---

## Step 2: Install Dependencies (10 minutes)

### Python Dependencies
```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install core packages
pip install openai
pip install agents
pip install fastapi
pip install uvicorn
pip install asyncpg
pip install aiokafka
pip install httpx
pip install pytest
pip install locust
pip install pydantic
pip install python-multipart

# Install channel integrations
pip install google-api-python-client
pip install google-auth
pip install twilio

# Save requirements
pip freeze > production/requirements.txt
```

### Node.js Dependencies (for Web Form)
```bash
# Initialize npm project
cd production/web-form
npm init -y

# Install React and Next.js
npm install react react-dom next

# Install additional packages
npm install axios

cd ../..
```

---

## Step 3: Create Context Files (10 minutes)

Main tumhare liye sample context files already create kar raha hoon. Yeh files `context/` folder mein hongi:

1. `company-profile.md` - Fake SaaS company details
2. `product-docs.md` - Product documentation
3. `sample-tickets.json` - Sample customer inquiries
4. `escalation-rules.md` - Escalation guidelines
5. `brand-voice.md` - Communication style

**Yeh files automatically create ho jayengi next steps mein.**

---

## Step 4: Start Incubation with Claude Code (5 minutes)

### Open Claude Code aur yeh prompt use karo:

```
I'm starting Hackathon 5 - Building a Customer Success Digital FTE.

I have prepared context files in the /context folder:
- company-profile.md (company details)
- product-docs.md (product documentation)
- sample-tickets.json (50+ sample inquiries from Email, WhatsApp, and Web Form)
- escalation-rules.md (when to escalate)
- brand-voice.md (communication style)

Please help me:
1. Read and analyze all context files
2. Identify patterns in the sample tickets across different channels
3. Note the differences between Email, WhatsApp, and Web Form inquiries
4. Start building a prototype that can handle customer queries from any channel

Let's begin by analyzing the sample tickets. What patterns do you see?
```

---

## Step 5: Track Your Progress

### Create a progress tracker file:

```bash
# Create progress file
touch PROGRESS.md
```

**Daily update karo:**
```markdown
# Hackathon 5 Progress

## Day 1 - [Date]
- [x] Project setup complete
- [x] Dependencies installed
- [x] Context files created
- [ ] Initial exploration with Claude Code
- [ ] Prototype started

## Day 2 - [Date]
- [ ] Prototype complete
- [ ] MCP server created
- [ ] Skills defined
- [ ] Requirements crystallized

## Day 3 - [Date]
...
```

---

## Quick Reference Commands

### Development
```bash
# Start FastAPI server
uvicorn production.api.main:app --reload --port 8000

# Run tests
pytest production/tests/ -v

# Run load tests
locust -f production/tests/load_test.py --host=http://localhost:8000
```

### Docker (Local Development)
```bash
# Build image
docker build -t customer-success-fte:latest .

# Run with docker-compose
docker-compose up -d

# View logs
docker-compose logs -f
```

### Kubernetes
```bash
# Apply all manifests
kubectl apply -f production/k8s/

# Check pods
kubectl get pods -n customer-success-fte

# View logs
kubectl logs -f deployment/fte-api -n customer-success-fte

# Delete everything
kubectl delete namespace customer-success-fte
```

### Database
```bash
# Connect to PostgreSQL
psql -h localhost -U postgres -d fte_db

# Run schema
psql -h localhost -U postgres -d fte_db -f production/database/schema.sql

# Check tables
\dt
```

---

## Environment Setup Checklist

### Before Starting:
- [ ] Python 3.9+ installed
- [ ] Node.js 16+ installed
- [ ] Docker Desktop installed
- [ ] Git installed
- [ ] PostgreSQL installed (or Docker)
- [ ] Code editor (VS Code recommended)

### API Keys Needed:
- [ ] OpenAI API key
- [ ] Gmail API credentials (for development)
- [ ] Twilio account (free sandbox)

### Optional (for production):
- [ ] Kubernetes cluster access
- [ ] Kafka cluster (or Confluent Cloud)
- [ ] Domain name for ingress

---

## Troubleshooting

### Issue: Import errors
```bash
# Solution: Reinstall dependencies
pip install -r production/requirements.txt
```

### Issue: Port already in use
```bash
# Solution: Change port or kill process
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### Issue: Database connection failed
```bash
# Solution: Check PostgreSQL is running
# Windows
net start postgresql-x64-14

# Linux/Mac
sudo systemctl start postgresql
```

### Issue: Kubernetes pods not starting
```bash
# Solution: Check logs and describe pod
kubectl describe pod <pod-name> -n customer-success-fte
kubectl logs <pod-name> -n customer-success-fte
```

---

## Next Steps

1. ✅ **Setup complete** - You're ready to start!
2. 📖 **Read CLAUDE.md** - Understand the full project
3. 🔄 **Read WORKFLOW.md** - Follow the timeline
4. 🎯 **Start Incubation** - Open Claude Code and begin exploration
5. 📝 **Document Everything** - Keep notes in specs/discovery-log.md

---

## Important Files to Create During Hackathon

### Incubation Phase:
- `specs/discovery-log.md` - Your exploration findings
- `specs/customer-success-fte-spec.md` - Crystallized requirements
- `specs/transition-checklist.md` - Transition guide

### Specialization Phase:
- `production/database/schema.sql` - Database schema
- `production/agent/customer_success_agent.py` - Main agent
- `production/channels/gmail_handler.py` - Gmail integration
- `production/channels/whatsapp_handler.py` - WhatsApp integration
- `production/channels/web_form_handler.py` - Web form backend
- `production/web-form/SupportForm.jsx` - Web form frontend
- `production/api/main.py` - FastAPI application
- `production/workers/message_processor.py` - Message processor
- `production/kafka_client.py` - Kafka client

### Testing Phase:
- `production/tests/test_multichannel_e2e.py` - E2E tests
- `production/tests/load_test.py` - Load tests

---

## Time Estimates

| Phase | Time | What You'll Build |
|-------|------|-------------------|
| Setup | 30 min | Project structure, dependencies |
| Incubation | 14-16 hours | Prototype, MCP server, skills |
| Transition | 3-4 hours | Requirements, planning |
| Specialization | 20-24 hours | Production code, deployment |
| Testing | 7-8 hours | Tests, validation |
| **Total** | **48-56 hours** | **Complete Digital FTE** |

---

## Success Indicators

### After Day 1:
✅ Prototype handles queries from all channels  
✅ MCP server with 5+ tools working  
✅ Discovery log has 10+ findings

### After Day 3:
✅ All three channels can receive messages  
✅ All three channels can send responses  
✅ Database schema created

### After Day 5:
✅ Pods running on Kubernetes  
✅ Health checks passing  
✅ Can process messages end-to-end

### After Day 6:
✅ All E2E tests passing  
✅ Load test completed  
✅ Ready for 24-hour test

---

## Resources at Your Fingertips

### Documentation:
- `CLAUDE.md` - Complete guide
- `WORKFLOW.md` - Detailed timeline
- `QUICKSTART.md` - This file
- `context/` - Sample data for incubation

### External Links:
- [OpenAI Agents SDK](https://platform.openai.com/docs/agents)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [Twilio WhatsApp](https://www.twilio.com/docs/whatsapp)
- [Gmail API](https://developers.google.com/gmail/api)

---

## Final Checklist Before Starting

- [ ] All dependencies installed
- [ ] Project structure created
- [ ] Context files ready
- [ ] Claude Code open
- [ ] CLAUDE.md read
- [ ] WORKFLOW.md reviewed
- [ ] Progress tracker created
- [ ] Ready to start incubation!

---

**Ab shuru karo! Tumhara Digital FTE tumhara intezar kar raha hai! 🚀**

**First prompt Claude Code ko do aur exploration shuru karo!**
