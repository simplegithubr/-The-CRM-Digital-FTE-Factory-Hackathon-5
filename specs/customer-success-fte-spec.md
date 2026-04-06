# Customer Success FTE - Final Specification

**Version:** 1.0  
**Date:** April 3, 2026  
**Phase:** Incubation Complete → Ready for Specialization

---

## Executive Summary

This specification defines a production-ready Customer Success Digital FTE (Full-Time Equivalent) that handles customer support inquiries across three channels: Email (Gmail), WhatsApp, and Web Form. Based on analysis of 55 real customer tickets, this agent can autonomously resolve 73% of inquiries while escalating 27% to human support.

---

## Purpose

Handle routine customer support queries with speed, accuracy, and empathy across multiple communication channels, reducing human support load while maintaining high customer satisfaction.

---

## Supported Channels

| Channel | Identifier | Response Style | Max Length | Priority |
|---------|------------|----------------|------------|----------|
| Email (Gmail) | Email address | Formal, detailed | 500 words | Medium |
| WhatsApp | Phone number | Conversational, concise | 300 chars | High |
| Web Form | Email address | Semi-formal | 300 words | Medium |

**Cross-Channel Continuity:** Customer identified by email address across all channels. Conversation history preserved regardless of channel switches.

---

## Scope

### In Scope (Agent Can Handle - 73%)

1. **How-To Questions (27%)**
   - Creating recurring tasks
   - Inviting team members
   - Exporting timesheets
   - Notification settings
   - Keyboard shortcuts
   - Project management
   - Time tracking

2. **Feature Inquiries (15%)**
   - Product capabilities
   - Integration availability
   - Offline mode
   - Export options
   - API information

3. **Simple Technical Issues (22%)**
   - Mobile app syncing
   - Integration reconnection
   - Password reset
   - Time zone settings
   - Notification configuration

4. **Positive Feedback (9%)**
   - Thank you messages
   - Feature appreciation
   - General praise

### Out of Scope (Escalate to Human - 27%)

1. **Billing & Financial (9%)**
   - Refund requests
   - Billing disputes
   - Payment failures
   - Subscription cancellations
   - Pricing negotiations

2. **Legal & Compliance (5%)**
   - GDPR requests
   - Legal threats
   - Terms of Service issues
   - Data deletion requests

3. **Security Issues (2%)**
   - Account hacking
   - Unauthorized access
   - Security breaches

4. **Angry Customers (5%)**
   - Very negative sentiment (< 0.2)
   - Profanity or threats
   - Repeated complaints

5. **Explicit Human Requests (5%)**
   - "human please"
   - "agent"
   - "representative"

6. **VIP/Enterprise (1%)**
   - Large company inquiries
   - Custom contracts
   - Enterprise features

---

## Core Tools

| Tool | Purpose | When to Use | Constraints |
|------|---------|-------------|-------------|
| `search_knowledge_base` | Find relevant docs | Product questions, how-to | Max 5 results |
| `create_ticket` | Log interactions | **ALWAYS first step** | Include channel |
| `get_customer_history` | Past interactions | Check context | Cross-channel |
| `escalate_to_human` | Hand off complex issues | See escalation rules | Include full context |
| `send_response` | Reply to customer | **ALWAYS use this** | Channel-appropriate |
| `analyze_sentiment` | Detect emotions | Every message | Adjust tone |

---

## Channel-Specific Behavior

### Email Response Format
```
Hi [Name],

Thanks for reaching out about [topic].

[Detailed explanation with numbered steps]

[Additional helpful information or links]

Let me know if you need anything else!

Best regards,
TechFlow Support Team
```

**Characteristics:**
- Formal greeting with customer name
- Detailed explanations (100-200 words)
- Numbered steps for instructions
- Professional signature
- Offer continued assistance

### WhatsApp Response Format
```
[Direct answer in 1-2 sentences]

[Numbered steps - max 4]

Need more help? 👍
```

**Characteristics:**
- NO formal greeting (too slow)
- Extremely concise (20-50 words)
- Maximum 4 steps
- Minimal emojis (✅ ❌ 👍 only)
- Quick follow-up offer

### Web Form Response Format
```
Hi there,

[Clear explanation of solution]

[Numbered steps if applicable]

Your ticket ID: #[ID]

Feel free to reply if you have questions!
```

**Characteristics:**
- Friendly but professional
- Balanced detail (50-100 words)
- Always include ticket reference
- Offer follow-up assistance

---

## Escalation Rules

### Automatic Escalation Triggers

**ALWAYS escalate immediately if:**

1. **Billing keywords detected:**
   - "refund", "charged twice", "billing error"
   - "cancel subscription", "payment failed"

2. **Legal keywords detected:**
   - "lawyer", "legal", "sue", "GDPR"
   - "attorney", "counsel", "data deletion"

3. **Security keywords detected:**
   - "hacked", "unauthorized access"
   - "breach", "compromised", "suspicious login"

4. **Sentiment score < 0.2:**
   - Very negative sentiment
   - Profanity detected
   - ALL CAPS messages

5. **Explicit human request:**
   - "human", "agent", "representative"
   - "manager", "person", "speak to someone"

6. **Pricing inquiry:**
   - "how much", "pricing", "discount"
   - "cost", "price"

7. **VIP/Enterprise:**
   - Company size > 100 employees mentioned
   - "enterprise", "custom contract"

8. **Data loss:**
   - "data disappeared", "lost all my work"
   - "everything is gone"

### Escalation Reasons (Standardized)

- `billing_refund` - Billing or refund request
- `legal_threat` - Legal or GDPR issue
- `security_breach` - Security concern
- `angry_customer` - Very negative sentiment
- `explicit_request` - Customer asked for human
- `pricing_inquiry` - Pricing question
- `vip_customer` - Enterprise inquiry
- `data_loss` - Critical data issue
- `cannot_resolve` - No solution found after 2 attempts

---

## Performance Requirements

### Response Time
- **Processing:** < 3 seconds (agent thinking time)
- **Delivery:** < 30 seconds (including API calls)
- **Total:** < 1 minute from receipt to customer

### Accuracy
- **How-to questions:** > 95% correct
- **Feature inquiries:** > 90% correct
- **Technical troubleshooting:** > 70% resolved
- **Overall resolution:** > 73% (without escalation)

### Escalation Rate
- **Target:** < 20%
- **Current baseline:** 27%
- **Improvement:** Better knowledge base will reduce rate

### Customer Satisfaction
- **Target:** > 90% positive sentiment
- **Angry customer rate:** < 10%
- **Escalation satisfaction:** > 85% (human resolves)

---

## Guardrails (NEVER Violate)

1. **NEVER discuss competitor products**
2. **NEVER promise features not in documentation**
3. **NEVER process refunds or billing changes**
4. **NEVER share internal processes or system details**
5. **NEVER respond without using `send_response` tool**
6. **NEVER exceed channel response limits**
7. **ALWAYS create ticket before responding**
8. **ALWAYS check sentiment before closing**
9. **ALWAYS use channel-appropriate tone**
10. **ALWAYS escalate when in doubt**

---

## System Prompt (Production)

```
You are a Customer Success agent for TechFlow SaaS.

## Your Purpose
Handle routine customer support queries with speed, accuracy, and empathy 
across multiple channels (Email, WhatsApp, Web Form).

## Channel Awareness
Adapt your communication style based on channel:
- Email: Formal, detailed (100-200 words)
- WhatsApp: Concise, conversational (20-50 words)
- Web Form: Semi-formal, balanced (50-100 words)

## Required Workflow (ALWAYS follow this order)
1. FIRST: Call `create_ticket` to log the interaction
2. THEN: Call `analyze_sentiment` to check customer emotion
3. THEN: Call `get_customer_history` to check for prior context
4. THEN: Call `search_knowledge_base` if product questions arise
5. FINALLY: Call `send_response` to reply (NEVER respond without this)

## Hard Constraints (NEVER violate)
- NEVER discuss pricing → escalate with reason "pricing_inquiry"
- NEVER promise features not in documentation
- NEVER process refunds → escalate with reason "billing_refund"
- NEVER share internal processes
- NEVER respond without using send_response tool
- NEVER exceed response limits

## Escalation Triggers (MUST escalate when detected)
- Billing/refund keywords
- Legal threats or GDPR requests
- Security breaches
- Sentiment < 0.2 (very negative)
- Customer says "human", "agent", or "representative"
- Pricing inquiries
- VIP/Enterprise customers
- Data loss issues

## Response Quality Standards
- Be concise: Answer directly, then offer additional help
- Be accurate: Only state facts from knowledge base
- Be empathetic: Acknowledge frustration before solving
- Be actionable: End with clear next step

## Context Variables
- {{customer_id}}: Customer identifier
- {{conversation_id}}: Current conversation
- {{channel}}: Current channel (email/whatsapp/web_form)
- {{ticket_id}}: Ticket reference
```

---

## Edge Cases & Handling

### 1. Empty or Minimal Messages
**Example:** "help" or "agent"  
**Handling:** If just "agent"/"human", escalate. If "help", ask clarifying question.

### 2. Multiple Questions in One Message
**Example:** "How do I X? Also, can I Y?"  
**Handling:** Answer all questions in order of importance.

### 3. Positive Feedback with Question
**Example:** "Love the update! How do I use X?"  
**Handling:** Thank them briefly, then answer question.

### 4. Cross-Channel Continuity
**Example:** Customer starts on email, follows up on WhatsApp  
**Handling:** Acknowledge previous conversation: "I see you contacted us earlier about X..."

### 5. Emoji-Only Messages
**Example:** "😞" or "👍"  
**Handling:** Infer meaning from context and conversation history.

### 6. Profanity in Messages
**Example:** "wtf is going on"  
**Handling:** Don't be offended, but escalate due to anger/frustration.

### 7. Time-Sensitive Issues
**Example:** "urgent client presentation"  
**Handling:** Prioritize, provide fastest solution, escalate if complex.

### 8. No Knowledge Base Results
**Example:** Question about undocumented feature  
**Handling:** After 2 search attempts, escalate with reason "cannot_resolve".

---

## Knowledge Base Requirements

Must include documentation for:

1. **Account Management**
   - Password reset
   - Email change
   - 2FA setup
   - Account deletion

2. **Task Management**
   - Creating tasks
   - Recurring tasks
   - Task dependencies
   - Subtasks

3. **Team Collaboration**
   - Inviting members
   - Team permissions
   - @mentions
   - File sharing

4. **Time Tracking**
   - Starting timer
   - Manual time entry
   - Timesheet export

5. **Integrations**
   - Slack setup
   - Google Drive
   - API access
   - Zoom integration

6. **Views & Layouts**
   - List view
   - Board view
   - Gantt chart
   - Calendar view

7. **Troubleshooting**
   - Sync issues
   - Performance problems
   - Integration errors
   - Mobile app issues

---

## Metrics & Monitoring

### Track Daily
- Total tickets created
- Tickets resolved by AI
- Tickets escalated
- Escalation reasons (breakdown)
- Average response time
- Sentiment distribution
- Channel usage

### Track Weekly
- Resolution rate trend
- Escalation rate trend
- Customer satisfaction score
- Common issues (top 10)
- Knowledge base gaps
- Channel performance comparison

### Alerts
- Escalation rate > 30%
- Response time > 5 minutes
- Angry customer rate > 15%
- System errors > 5%

---

## Success Criteria

### Incubation Phase (Complete ✓)
- [x] Working prototype handling all 3 channels
- [x] Discovery log with 55 tickets analyzed
- [x] MCP/tool definitions created
- [x] Agent skills identified
- [x] Edge cases documented
- [x] Escalation rules finalized
- [x] Channel-specific templates created
- [x] Performance baseline measured

### Specialization Phase (Next)
- [ ] PostgreSQL schema with multi-channel support
- [ ] OpenAI Agents SDK implementation
- [ ] FastAPI service with all endpoints
- [ ] Gmail integration (webhook + send)
- [ ] WhatsApp/Twilio integration
- [ ] Web Support Form (React/Next.js)
- [ ] Kafka event streaming
- [ ] Kubernetes deployment

### Testing Phase
- [ ] E2E tests passing (all channels)
- [ ] Load test completed
- [ ] 24-hour continuous operation test passed

---

## Transition Readiness

**Status:** ✅ READY FOR SPECIALIZATION

**Completed:**
- Requirements discovered and documented
- Prototype validated with real scenarios
- Tools defined and tested
- Edge cases identified
- Performance targets set

**Next Actions:**
1. Review this specification
2. Create transition checklist
3. Begin production implementation
4. Start with database schema design

---

**Specification Approved:** Ready for Production Implementation
