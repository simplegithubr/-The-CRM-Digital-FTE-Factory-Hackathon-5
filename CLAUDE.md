# 🏭 CRM Digital FTE Factory - Hackathon 5

## Project Overview

**Build Your First 24/7 AI Employee: From Incubation to Production**

Yeh hackathon complete Agent Maturity Model implement karta hai by building a real Digital FTE (Full-Time Equivalent) - ek AI employee jo 24/7 kaam karta hai customer support handle karte hue multiple communication channels par.

**Duration:** 48-72 Development Hours  
**Difficulty:** Advanced  
**Goal:** Production-grade Customer Success AI agent banana jo Email (Gmail), WhatsApp, aur Web Form se inquiries handle kare

---

## 🎯 Business Problem

Ek **Customer Success FTE** banana hai growing SaaS company ke liye jo:

- Customer questions handle kare product ke baare mein 24/7
- **Teen channels** se inquiries accept kare: Email (Gmail), WhatsApp, aur Web Form
- Complex issues ko properly triage aur escalate kare
- Sare interactions ko PostgreSQL-based ticket management system mein track kare (aapka custom CRM)
- Daily reports generate kare customer sentiment par
- Resolved tickets se seekhe aur responses improve kare

**Target:** Digital FTE banana jo <$1,000/year mein operate kare vs $75,000/year human FTE cost

---

## 🏗️ Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                     MULTI-CHANNEL INTAKE ARCHITECTURE                        │
│                                                                              │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                 │
│   │    Gmail     │    │   WhatsApp   │    │   Web Form   │                 │
│   │   (Email)    │    │  (Messaging) │    │  (Website)   │                 │
│   └──────┬───────┘    └──────┬───────┘    └──────┬───────┘                 │
│          │                   │                   │                          │
│          ▼                   ▼                   ▼                          │
│   ┌──────────────┐    ┌──────────────┐    ┌──────────────┐                 │
│   │ Gmail API /  │    │   Twilio     │    │   FastAPI    │                 │
│   │   Webhook    │    │   Webhook    │    │   Endpoint   │                 │
│   └──────┬───────┘    └──────┬───────┘    └──────┬───────┘                 │
│          │                   │                   │                          │
│          └───────────────────┼───────────────────┘                          │
│                              ▼                                               │
│                    ┌─────────────────┐                                      │
│                    │  Unified Ticket │                                      │
│                    │    Ingestion    │                                      │
│                    │     (Kafka)     │                                      │
│                    └────────┬────────┘                                      │
│                             │                                                │
│                             ▼                                                │
│                    ┌─────────────────┐                                      │
│                    │   Customer      │                                      │
│                    │   Success FTE   │                                      │
│                    │    (Agent)      │                                      │
│                    └────────┬────────┘                                      │
│                             │                                                │
│              ┌──────────────┼──────────────┐                                │
│              ▼              ▼              ▼                                 │
│         Reply via      Reply via     Reply via                              │
│          Email         WhatsApp       Web/API                               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 📋 Do-Stage Development Process

### **Stage 1: Incubation Phase (Hours 1-16)**
**Tool:** Claude Code (General Agent)  
**Goal:** Explore, prototype, aur requirements discover karna

**Activities:**
1. Claude Code ke saath initial exploration
2. Working prototype banana
3. Edge cases aur patterns discover karna
4. MCP server create karna tools ke saath
5. Agent skills define karna
6. Requirements crystallize karna

**Deliverables:**
- Working prototype jo kisi bhi channel se queries handle kare
- Discovery log jo requirements document kare
- MCP server with 5+ tools
- Agent skills manifest
- Channel-specific response templates
- Test dataset with 20+ edge cases per channel

### **Stage 2: Specialization Phase (Hours 17-40)**
**Tool:** OpenAI Agents SDK (Custom Agent)  
**Goal:** Prototype ko production-grade system mein transform karna

**Activities:**
1. PostgreSQL schema design karna (aapka CRM system)
2. Channel integrations banana (Gmail, WhatsApp, Web Form)
3. OpenAI Agents SDK agent implement karna
4. Unified message processor create karna
5. Kafka event streaming setup karna
6. Kubernetes par deploy karna

**Deliverables:**
- PostgreSQL schema with multi-channel support
- OpenAI Agents SDK implementation
- FastAPI service with all channel endpoints
- Gmail integration (webhook + send)
- WhatsApp/Twilio integration (webhook + send)
- **Web Support Form (REQUIRED)** - Complete React/Next.js component
- Kafka event streaming
- Kubernetes manifests

### **Stage 3: Integration & Testing (Hours 41-48)**
**Goal:** 24/7 readiness validate karna

**Activities:**
1. Multi-channel E2E testing
2. Load testing
3. 24-hour continuous operation test
4. Documentation

---

## 🛠️ Tech Stack

### Core Technologies
- **General Agent:** Claude Code (incubation ke liye)
- **Custom Agent:** OpenAI Agents SDK with GPT-4o
- **API Framework:** FastAPI (Python)
- **Database/CRM:** PostgreSQL 16 with pgvector extension
- **Event Streaming:** Apache Kafka
- **Container Orchestration:** Kubernetes
- **Frontend:** React/Next.js (Web Support Form ke liye)

### Channel Integrations
- **Email:** Gmail API with Pub/Sub
- **WhatsApp:** Twilio WhatsApp API
- **Web Form:** Custom FastAPI endpoint + React component

---

## 📁 Project Structure

```
project-root/
├── context/                      # Incubation context files
│   ├── company-profile.md        # Fake SaaS company details
│   ├── product-docs.md           # Product documentation
│   ├── sample-tickets.json       # 50+ sample inquiries (multi-channel)
│   ├── escalation-rules.md       # When to involve humans
│   └── brand-voice.md            # Communication style
│
├── specs/                        # Requirements & discoveries
│   ├── discovery-log.md          # Exploration findings
│   ├── customer-success-fte-spec.md  # Crystallized spec
│   └── transition-checklist.md   # Incubation → Production guide
│
├── production/                   # Production code
│   ├── agent/
│   │   ├── customer_success_agent.py  # OpenAI Agents SDK agent
│   │   ├── tools.py              # @function_tool definitions
│   │   ├── prompts.py            # System prompts
│   │   └── formatters.py         # Channel-specific formatting
│   │
│   ├── channels/
│   │   ├── gmail_handler.py      # Gmail integration
│   │   ├── whatsapp_handler.py   # Twilio/WhatsApp integration
│   │   └── web_form_handler.py   # Web form API
│   │
│   ├── workers/
│   │   ├── message_processor.py  # Kafka consumer + agent runner
│   │   └── metrics_collector.py  # Background metrics
│   │
│   ├── api/
│   │   └── main.py               # FastAPI application
│   │
│   ├── database/
│   │   ├── schema.sql            # PostgreSQL schema
│   │   ├── migrations/           # Database migrations
│   │   └── queries.py            # Database access functions
│   │
│   ├── web-form/                 # REQUIRED: Support form frontend
│   │   └── SupportForm.jsx       # React component
│   │
│   ├── tests/
│   │   ├── test_agent.py
│   │   ├── test_channels.py
│   │   ├── test_multichannel_e2e.py
│   │   └── load_test.py
│   │
│   ├── k8s/                      # Kubernetes manifests
│   │   ├── namespace.yaml
│   │   ├── configmap.yaml
│   │   ├── secrets.yaml
│   │   ├── deployment-api.yaml
│   │   ├── deployment-worker.yaml
│   │   ├── service.yaml
│   │   ├── ingress.yaml
│   │   └── hpa.yaml
│   │
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── requirements.txt
│
└── CLAUDE.md                     # This file
```

---

## 🚀 Implementation Roadmap

### Phase 1: Setup & Context (2-3 hours)

**Step 1: Project structure create karo**
```bash
mkdir -p context specs production/{agent,channels,workers,api,database,web-form,tests,k8s}
```

**Step 2: Context files prepare karo**
- `context/company-profile.md` - Fake SaaS company ki details
- `context/product-docs.md` - Product documentation
- `context/sample-tickets.json` - 50+ sample customer inquiries (all channels)
- `context/escalation-rules.md` - Kab escalate karna hai
- `context/brand-voice.md` - Communication style

**Step 3: Dependencies install karo**
```bash
pip install openai agents fastapi uvicorn asyncpg aiokafka httpx pytest locust
pip install google-api-python-client google-auth twilio
npm install react next
```

---

### Phase 2: Incubation with Claude Code (14-16 hours)

#### Exercise 1.1: Initial Exploration (2-3 hours)

**Claude Code ko prompt karo:**
```
I need to build a Customer Success AI agent for a SaaS company.

The agent should:
- Answer customer questions from product documentation
- Accept tickets from THREE channels: Gmail, WhatsApp, and a Web Form
- Know when to escalate to humans
- Track all interactions with channel source metadata

I've provided company context in the /context folder.
Help me explore what this system should look like.
Start by analyzing the sample tickets and identifying patterns across channels.
```

**Observe karo:**
- Claude Code kaise exploration plan karta hai
- Sample tickets mein kya patterns discover hote hain
- Channel-specific patterns (email = longer, WhatsApp = conversational)
- Kya questions puchhe jaate hain clarification ke liye

**Document karo:** `specs/discovery-log.md` mein

#### Exercise 1.2: Prototype Core Loop (4-5 hours)

**Claude Code ko prompt karo:**
```
Based on our analysis, let's prototype the core customer interaction loop.
Build a simple version that:
1. Takes a customer message as input (with channel metadata)
2. Normalizes the message regardless of source channel
3. Searches the product docs for relevant information
4. Generates a helpful response
5. Formats response appropriately for the channel (email vs chat style)
6. Decides if escalation is needed

Use Python. Start simple - we'll iterate.
```

**Iteration prompts:**
- "This crashes when the customer asks about pricing. Add handling."
- "WhatsApp messages are shorter. Adjust response style based on channel."
- "Email responses need proper greeting and signature."
- "Responses are too long for WhatsApp. Optimize for brevity."

#### Exercise 1.3: Add Memory and State (3-4 hours)

**Claude Code ko prompt karo:**
```
Our agent needs to remember context across a conversation.
If a customer asks follow-up questions, the agent should understand
they're continuing the same topic - even if they switch channels!

Add conversation memory. Also track:
- Customer sentiment
- Topics discussed
- Resolution status
- Original channel and any channel switches
- Customer identifier (email as primary key)
```

#### Exercise 1.4: Build MCP Server (3-4 hours)

**Claude Code ko prompt karo:**
```
Let's expose our customer success agent as an MCP server.
Create tools for:
- search_knowledge_base(query) -> relevant docs
- create_ticket(customer_id, issue, priority, channel) -> ticket_id
- get_customer_history(customer_id) -> past interactions across ALL channels
- escalate_to_human(ticket_id, reason) -> escalation_id
- send_response(ticket_id, message, channel) -> delivery_status

Follow the MCP specification for tool definitions.
```

#### Exercise 1.5: Define Agent Skills (2-3 hours)

**Claude Code ko prompt karo:**
```
Based on what we've built, let's formalize the agent's skills.
Create a skills manifest that defines:

1. Knowledge Retrieval Skill
2. Sentiment Analysis Skill
3. Escalation Decision Skill
4. Channel Adaptation Skill
5. Customer Identification Skill
```

**Incubation Deliverables Checklist:**
- [ ] Working prototype handling queries from any channel
- [ ] Discovery log documenting requirements
- [ ] MCP server with 5+ tools
- [ ] Agent skills defined and tested
- [ ] Edge cases documented
- [ ] Escalation rules crystallized
- [ ] Channel-specific response templates
- [ ] Performance baseline measured

**Create:** `specs/customer-success-fte-spec.md`

---

### Phase 3: Transition (3-4 hours)

#### Step 1: Extract Discoveries (1 hour)

`specs/transition-checklist.md` create karo:
```markdown
# Transition Checklist: General → Custom Agent

## 1. Discovered Requirements
- [ ] Requirement 1: _____________
- [ ] Requirement 2: _____________

## 2. Working Prompts
### System Prompt That Worked:
[Paste working system prompt]

## 3. Edge Cases Found
| Edge Case | How Handled | Test Case |
|-----------|-------------|-----------|
| Empty message | Return helpful prompt | Yes |

## 4. Response Patterns
- Email: [describe]
- WhatsApp: [describe]
- Web: [describe]

## 5. Performance Baseline
- Response time: ___ seconds
- Accuracy: ___%
- Escalation rate: ___%
```

#### Step 2: Map Code to Production (1 hour)

Document karo kaise prototype production mein map hoga:
- Prototype script → `agent/customer_success_agent.py`
- MCP tools → `@function_tool` functions
- In-memory data → PostgreSQL tables
- Print statements → Structured logging + Kafka
- Manual testing → pytest suite

#### Step 3: Transform Tools (1 hour)

MCP tools ko OpenAI Agents SDK format mein convert karo with:
- Pydantic input validation
- Error handling
- Database integration
- Vector search

#### Step 4: Create Test Suite (1 hour)

`production/tests/test_transition.py` create karo

---

### Phase 4: Database Schema (2-3 hours)

**File:** `production/database/schema.sql`

**Key tables:**
- `customers` - Unified customer database
- `customer_identifiers` - Cross-channel matching
- `conversations` - Conversation tracking with channel
- `messages` - All messages with channel metadata
- `tickets` - Support ticket management
- `knowledge_base` - Product docs with vectors
- `channel_configs` - Channel configurations
- `agent_metrics` - Performance tracking

**Important:** Yeh PostgreSQL database hi aapka CRM system hai!

---

### Phase 5: Channel Integrations (4-5 hours)

#### Gmail Integration
**File:** `production/channels/gmail_handler.py`

Features:
- Gmail API authentication
- Pub/Sub push notifications
- Message parsing
- Reply sending with threading

#### WhatsApp Integration
**File:** `production/channels/whatsapp_handler.py`

Features:
- Twilio WhatsApp API
- Webhook signature validation
- Message processing
- Response sending (1600 char limit)

#### Web Support Form (REQUIRED)
**Files:**
- `production/channels/web_form_handler.py` (Backend)
- `production/web-form/SupportForm.jsx` (Frontend)

Features:
- Form validation
- Category/priority selection
- Ticket creation
- Status checking
- Success confirmation

---

### Phase 6: OpenAI Agents SDK (4-5 hours)

**File:** `production/agent/customer_success_agent.py`

**Key components:**
1. Channel enum for type safety
2. Pydantic input models
3. @function_tool functions:
   - `search_knowledge_base` - Vector search
   - `create_ticket` - Log with channel tracking
   - `get_customer_history` - Cross-channel history
   - `escalate_to_human` - Escalation with Kafka
   - `send_response` - Channel-aware sending

4. Channel-aware formatting:
   - Email: Formal with greeting/signature
   - WhatsApp: Concise (<300 chars)
   - Web: Semi-formal

5. System prompt with:
   - Channel awareness
   - Hard constraints
   - Escalation triggers
   - Cross-channel continuity

---

### Phase 7: Message Processing (3-4 hours)

**File:** `production/workers/message_processor.py`

Features:
- Kafka consumer for unified queue
- Customer resolution across channels
- Conversation management
- Message storage with metadata
- Agent execution with context
- Metrics publishing
- Error handling

---

### Phase 8: Kafka Setup (2-3 hours)

**File:** `production/kafka_client.py`

**Topics:**
- `fte.tickets.incoming` - Unified queue
- `fte.channels.email.inbound`
- `fte.channels.whatsapp.inbound`
- `fte.channels.webform.inbound`
- `fte.escalations`
- `fte.metrics`
- `fte.dlq` - Dead letter queue

---

### Phase 9: FastAPI Service (3-4 hours)

**File:** `production/api/main.py`

**Endpoints:**
- `POST /webhooks/gmail` - Gmail notifications
- `POST /webhooks/whatsapp` - Twilio webhook
- `POST /support/submit` - Web form submission
- `GET /support/ticket/{id}` - Ticket status
- `GET /conversations/{id}` - History
- `GET /customers/lookup` - Customer lookup
- `GET /metrics/channels` - Channel metrics
- `GET /health` - Health check

---

### Phase 10: Kubernetes Deployment (4-5 hours)

**Files in `production/k8s/`:**
- `namespace.yaml` - Dedicated namespace
- `configmap.yaml` - Environment config
- `secrets.yaml` - API keys
- `deployment-api.yaml` - API pods (3 replicas)
- `deployment-worker.yaml` - Worker pods (3 replicas)
- `service.yaml` - Internal service
- `ingress.yaml` - External access
- `hpa.yaml` - Auto-scaling (3-20 API, 3-30 workers)

**Deploy:**
```bash
kubectl apply -f production/k8s/
```

---

### Phase 11: Testing (7-8 hours)

#### Multi-Channel E2E Tests
**File:** `production/tests/test_multichannel_e2e.py`

Test classes:
- `TestWebFormChannel`
- `TestEmailChannel`
- `TestWhatsAppChannel`
- `TestCrossChannelContinuity`
- `TestChannelMetrics`

#### Load Testing
**File:** `production/tests/load_test.py`

```bash
locust -f production/tests/load_test.py --host=http://localhost:8000
```

#### 24-Hour Test
Requirements:
- 100+ web form submissions
- 50+ Gmail messages
- 50+ WhatsApp messages
- 10+ cross-channel customers
- Random pod kills every 2 hours

Metrics:
- Uptime > 99.9%
- P95 latency < 3 seconds
- Escalation rate < 25%
- Cross-channel ID > 95%
- No message loss

---

## 🎯 Key Success Criteria

### Technical Implementation (50 points)
- [ ] Incubation shows iterative exploration
- [ ] Agent with all tools working
- [ ] **Complete Web Support Form** (REQUIRED)
- [ ] Gmail + WhatsApp handlers working
- [ ] Database schema with channel tracking
- [ ] Kubernetes deployment with scaling

### Operational Excellence (25 points)
- [ ] 24/7 readiness (survives restarts)
- [ ] Cross-channel continuity
- [ ] Channel-specific metrics

### Business Value (15 points)
- [ ] Channel-appropriate responses
- [ ] Clear documentation

### Innovation (10 points)
- [ ] Novel approaches
- [ ] Clear incubation → specialization progression

---

## 📚 Important Notes

### Kya BANANA Zaroori Hai
1. **Web Support Form** - Complete React/Next.js (REQUIRED)
2. **Gmail Integration** - Webhook + sending
3. **WhatsApp Integration** - Twilio webhook + sending
4. **PostgreSQL CRM** - Custom ticket system
5. **OpenAI Agents SDK Agent** - Production implementation
6. **Kubernetes Deployment** - Full manifests

### Kya NAHI Banana
- ❌ External CRM (Salesforce, HubSpot) - PostgreSQL hi CRM hai
- ❌ Full website - Sirf support form
- ❌ Production WhatsApp account - Sandbox kaafi hai
- ❌ Real customer data - Fake/test data use karo

### Channel Requirements

| Channel | Integration | You Build | Response |
|---------|------------|-----------|----------|
| Gmail | Gmail API + Pub/Sub | Webhook handler | Gmail API |
| WhatsApp | Twilio API | Webhook handler | Twilio API |
| Web Form | Next.js Form | **Complete UI** | API + Email |

---

## 🔧 Environment Variables

```bash
# OpenAI
OPENAI_API_KEY=sk-...

# Database
POSTGRES_HOST=localhost
POSTGRES_DB=fte_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=...

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092

# Gmail
GMAIL_CREDENTIALS=/path/to/credentials.json

# Twilio
TWILIO_ACCOUNT_SID=AC...
TWILIO_AUTH_TOKEN=...
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# Channel Configs
GMAIL_ENABLED=true
WHATSAPP_ENABLED=true
WEBFORM_ENABLED=true
```

---

## 🐛 Common Issues & Solutions

### Issue: Claude Code patterns nahi dhund raha
**Solution:** Zyada detailed sample tickets do with clear channel indicators

### Issue: MCP tools kaam nahi kar rahe
**Solution:** Tool definitions MCP specification ke mutabiq verify karo

### Issue: WhatsApp webhook signature fail ho raha
**Solution:** Twilio's RequestValidator use karo correct auth token ke saath

### Issue: Cross-channel customer identification fail
**Solution:** customer_identifiers table properly track kar raha hai ya nahi check karo

### Issue: Kubernetes pods crash ho rahe
**Solution:** Resource limits check karo, database connection pooling ensure karo

### Issue: Kafka messages consume nahi ho rahe
**Solution:** Consumer group ID aur topic names match kar rahe hain verify karo

---

## 📖 Resources

### Required Reading
- [Agent Maturity Model](https://agentfactory.panaversity.org/docs/General-Agents-Foundations/agent-factory-paradigm/the-2025-inflection-point#the-agent-maturity-model)
- [OpenAI Agents SDK Documentation](https://platform.openai.com/docs/agents)
- [Model Context Protocol Specification](https://modelcontextprotocol.io/)
- [Gmail API Documentation](https://developers.google.com/gmail/api)
- [Twilio WhatsApp API](https://www.twilio.com/docs/whatsapp)

### Recommended Tools
- Claude Code for exploration
- VS Code with Python and React extensions
- Docker Desktop
- Postman for API testing
- pgAdmin for PostgreSQL

---

## 🎓 Learning Outcomes

Is hackathon ko complete karne ke baad aap:

1. **Agent Maturity Model samjhoge** - General Agent (Claude Code) se Custom Agent (OpenAI SDK) tak ka full evolution

2. **Multi-Channel Architecture master karoge** - Multiple communication channels handle karne wala system

3. **Production AI Deployment seekhoge** - Real AI agent ko Kubernetes par deploy karna with scaling

4. **Custom CRM Systems banayenge** - PostgreSQL-based ticket management system

5. **Event-Driven Architecture implement karoge** - Kafka for asynchronous processing

6. **Channel-Aware AI create karoge** - Agent jo channel ke hisaab se communication style adapt kare

---

## 🚦 Getting Started

1. **Yeh puri document padho**
2. **Development environment setup karo**
3. **Project structure create karo**
4. **Context files prepare karo**
5. **Phase 1 shuru karo: Incubation with Claude Code**
6. **Implementation guide step-by-step follow karo**
7. **Continuously test karo**
8. **Kubernetes par deploy karo**
9. **24-hour test run karo**

---

## 📝 Claude Code ke liye Notes

Is project par kaam karte waqt:

1. **Incubation ke dauran:** Exploration, pattern discovery, aur rapid prototyping par focus karo. Production concerns ki fikar mat karo abhi.

2. **Transition ke dauran:** Jo kaam kiya wo carefully document karo. Transition phase success ke liye critical hai.

3. **Specialization ke dauran:** Production concerns par focus karo: error handling, scaling, monitoring, security.

4. **Testing:** Pehle har channel ko independently test karo, phir cross-channel scenarios.

5. **Deployment:** Local deployment se shuru karo (Docker Compose), phir Kubernetes par jao.

6. **Iteration:** Yeh iterative process hai. Pehli baar mein perfection ki expect mat karo.

**Yaad rakho:** Claude Code aapka development partner hai pure hackathon ke dauran, sirf incubation mein nahi. Isko use karo code generate karne, issues debug karne, aur implementation par iterate karne ke liye.

---

**Welcome to the future of customer support. Ab isko build karo!** 🚀
