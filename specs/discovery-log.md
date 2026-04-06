# Discovery Log - Customer Success FTE Incubation

**Date:** April 3, 2026  
**Phase:** Incubation  
**Tickets Analyzed:** 55 (Email: 19, WhatsApp: 18, Web Form: 18)

---

## 📊 Executive Summary

After analyzing 55 real customer inquiries across three channels (Email, WhatsApp, Web Form), clear patterns emerged that will guide our AI agent design. The most critical finding: **channel matters significantly** - customers communicate differently and expect different response styles based on their chosen channel.

**Key Metrics:**
- **Escalation Rate:** 27% (15/55 tickets require human intervention)
- **Simple How-To:** 27% (15/55 tickets)
- **Technical Issues:** 22% (12/55 tickets)
- **Positive Feedback:** 9% (5/55 tickets)

---

## 🔍 Channel-Specific Patterns

### Email Channel (19 tickets)

**Communication Style:**
- **Length:** 50-150 words average
- **Tone:** Formal, professional
- **Structure:** Greeting + context + detailed question + polite closing
- **Grammar:** Complete sentences, proper punctuation, capitalization
- **Expectations:** Detailed, comprehensive responses

**Examples:**
```
"Hi, I need to create a task that repeats every Monday for our weekly 
team meeting. I can't figure out how to set this up. Can you help?"

"Our Slack integration stopped working yesterday. We're not receiving 
any notifications in our #projects channel anymore. I've tried 
disconnecting and reconnecting but it's still not working."
```

**Response Strategy:**
- Use formal greeting (Hi [Name], Dear [Name])
- Provide detailed step-by-step instructions
- Include additional context and helpful tips
- Offer follow-up assistance
- Professional signature
- Length: 100-200 words

**Edge Cases Found:**
1. **Urgent/Critical emails** use ALL CAPS in subject (tickets 7, 22)
2. **Angry customers** write long, emotional messages (ticket 10)
3. **Legal issues** are formal and demand specific actions (tickets 13, 19, 52)

---

### WhatsApp Channel (18 tickets)

**Communication Style:**
- **Length:** 3-10 words average (extremely concise)
- **Tone:** Casual, conversational, sometimes abrupt
- **Structure:** No greeting, direct question, minimal context
- **Grammar:** Often lowercase, minimal/no punctuation
- **Emojis:** Frequently used (😍, 😞, 👍, 🙏, 🎉)
- **Expectations:** Quick, concise answers

**Examples:**
```
"forgot password help"
"human please"
"can i add custom fields to tasks?"
"app keeps crashing when i open gantt view 😞"
"wtf is going on with your servers? been down for 2 hours"
```

**Response Strategy:**
- NO formal greeting (too slow)
- Direct answer first
- Use numbered lists for steps (max 3-4 steps)
- Keep under 50 words (ideally under 30)
- Use emojis sparingly (✅ ❌ 👍)
- Offer quick follow-up
- Length: 20-50 words MAX

**Edge Cases Found:**
1. **Single-word requests:** "human", "agent", "representative" → Immediate escalation
2. **Profanity/anger:** "wtf", "trash" → Escalate to human
3. **Positive feedback:** Very short with emojis → Quick acknowledgment
4. **Extremely terse:** "forgot password help" → Infer full question

**Critical Insight:** WhatsApp users are IMPATIENT. Long responses will frustrate them.

---

### Web Form Channel (18 tickets)

**Communication Style:**
- **Length:** 20-50 words average
- **Tone:** Semi-formal, balanced
- **Structure:** Subject line + clear problem description
- **Grammar:** Proper but not overly formal
- **Expectations:** Professional but friendly responses

**Examples:**
```
Subject: "Mobile app not syncing"
Message: "I'm using the iOS app and my tasks aren't syncing with the 
desktop version. I created 5 tasks on my phone this morning but they 
don't show up on my computer."

Subject: "How to export timesheet data?"
Message: "I need to export our team's timesheet data for the last month 
to send to our client. What format options are available?"
```

**Response Strategy:**
- Use friendly greeting (Hi there, Hello)
- Provide clear solution with steps
- Include ticket reference number
- Offer additional help
- Semi-formal tone
- Length: 50-100 words

**Edge Cases Found:**
1. **Enterprise inquiries** are detailed and mention company size (ticket 27)
2. **Feature requests** are polite and ask about roadmap (ticket 24)
3. **Technical issues** provide specific details (device, version, etc.)

---

## 🚨 Escalation Patterns (15 tickets - 27%)

### Category 1: Billing & Financial (5 tickets)
**Tickets:** 3, 31, 36, 43, 54

**Triggers:**
- "charged twice", "refund"
- "cancel subscription"
- "payment failed"
- "discount" inquiries
- "pricing" questions

**Why Escalate:** Requires authorization, financial decisions, account access

**Example:**
```
"I was charged twice this month for my Professional plan. My credit card 
shows two charges of $144 each on March 1st. I need this resolved 
immediately and want a refund for the duplicate charge."
```

---

### Category 2: Legal & Compliance (3 tickets)
**Tickets:** 13, 19, 52

**Triggers:**
- "GDPR", "data deletion"
- "lawyer", "legal counsel"
- "Terms of Service violation"
- Mentions of lawsuits or legal action

**Why Escalate:** Legal liability, requires legal team involvement

**Example:**
```
"Under GDPR Article 17, I request the complete deletion of all my 
personal data from your systems."

"My lawyer will be contacting you about compensation."
```

---

### Category 3: Security Breaches (1 ticket)
**Tickets:** 7

**Triggers:**
- "hacked", "unauthorized access"
- "suspicious login"
- "account compromised"

**Why Escalate:** Critical security issue, requires immediate expert attention

**Example:**
```
"Someone logged into my account from an IP address in Russia. I'm based 
in California and I didn't authorize this."
```

---

### Category 4: Angry/Frustrated Customers (3 tickets)
**Tickets:** 10, 29, 47

**Triggers:**
- ALL CAPS in message
- Profanity ("wtf", "trash")
- "RIDICULOUS", "unacceptable"
- Threats to leave/switch
- Sentiment score < 0.3

**Why Escalate:** Requires human empathy, de-escalation skills

**Examples:**
```
"This is the THIRD time I'm contacting you about the same bug. This is 
completely unacceptable and we're losing important work. I want to speak 
to a manager NOW."

"your app is trash. nothing works. worst $12 i ever spent"
```

---

### Category 5: Explicit Human Requests (3 tickets)
**Tickets:** 14, 35, 41

**Triggers:**
- "human please"
- "agent"
- "representative please"
- "speak to a manager"

**Why Escalate:** Customer explicitly wants human interaction

---

### Category 6: VIP/Enterprise (1 ticket)
**Tickets:** 27

**Triggers:**
- Large company size mentioned (500+ employees)
- "enterprise plan"
- "custom contract", "SSO"
- "dedicated support"

**Why Escalate:** High-value opportunity, requires sales team

---

### Category 7: Data Loss (1 ticket)
**Tickets:** 22

**Triggers:**
- "data disappeared", "data is GONE"
- "lost all my work"
- Critical data issues

**Why Escalate:** Critical issue, requires technical investigation

---

## ✅ Can Handle with AI (40 tickets - 73%)

### Category 1: How-To Questions (15 tickets)
**Tickets:** 1, 9, 15, 18, 26, 30, 34, 40, 42, 45, 53, 55

**Pattern:** Straightforward questions about product features

**Examples:**
- "How do I create a recurring task?"
- "How to invite team members?"
- "How to export timesheet data?"
- "How do I delete a project?"

**Response Strategy:**
1. Search knowledge base
2. Provide step-by-step instructions
3. Include relevant links
4. Offer additional help

**Success Rate:** Should be 95%+ with good knowledge base

---

### Category 2: Feature Inquiries (8 tickets)
**Tickets:** 11, 23, 24, 32, 44, 49, 51

**Pattern:** Questions about product capabilities

**Examples:**
- "Can I add custom fields to tasks?"
- "Does TechFlow work offline?"
- "Is there a desktop app?"
- "Can I export to Excel?"

**Response Strategy:**
1. Answer yes/no clearly
2. Explain how feature works (if available)
3. Suggest alternatives (if not available)
4. Log feature request (if not available)

---

### Category 3: Technical Troubleshooting (10 tickets)
**Tickets:** 4, 6, 17, 25, 28, 37, 39, 48

**Pattern:** Issues that can be resolved with standard troubleshooting

**Examples:**
- "Mobile app not syncing" → Check sync settings, refresh
- "Slack integration not working" → Reconnect integration
- "App keeps crashing" → Clear cache, update app
- "Google Drive authorization failed" → Reauthorize

**Response Strategy:**
1. Acknowledge the issue
2. Provide troubleshooting steps (3-5 steps max)
3. If steps don't work, escalate
4. Maximum 2 troubleshooting attempts before escalation

**Edge Case:** If customer says "I already tried that", escalate immediately

---

### Category 4: Positive Feedback (5 tickets)
**Tickets:** 8, 20, 38, 46, 50

**Pattern:** Customers expressing satisfaction

**Examples:**
- "love the new update! 😍"
- "thanks for the quick help yesterday!"
- "Absolutely love TechFlow!"

**Response Strategy:**
1. Thank them warmly
2. Acknowledge specific praise
3. Encourage continued use
4. Keep it brief (especially on WhatsApp)

**Example Response (WhatsApp):**
```
"Thank you! 🙏 So glad you're enjoying it! Let us know if you need 
anything else."
```

---

### Category 5: General Information (2 tickets)
**Tickets:** 12, 33

**Pattern:** Questions about product specs, documentation

**Examples:**
- "What's the API rate limit?"
- "API documentation unclear"

**Response Strategy:**
1. Provide specific information
2. Link to documentation
3. Offer to clarify if needed

---

## 🎯 Critical Design Decisions

### 1. Channel Detection is MANDATORY
Every incoming message MUST include channel metadata. The agent's response style depends entirely on the channel.

### 2. Response Length Limits
- **Email:** 100-200 words (detailed)
- **WhatsApp:** 20-50 words MAX (concise)
- **Web Form:** 50-100 words (balanced)

### 3. Escalation Decision Tree
```
Is it billing/refund? → YES → Escalate
Is it legal/GDPR? → YES → Escalate
Is it security breach? → YES → Escalate
Is customer angry (sentiment < 0.3)? → YES → Escalate
Did customer say "human"/"agent"? → YES → Escalate
Is it pricing inquiry? → YES → Escalate
Is it VIP/Enterprise? → YES → Escalate
Is it data loss? → YES → Escalate
Otherwise → Try to help (max 2 attempts)
```

### 4. Knowledge Base is Critical
73% of tickets can be resolved with good documentation. Knowledge base must include:
- How-to guides for all features
- Troubleshooting steps for common issues
- Feature availability information
- API documentation
- Account management guides

### 5. Sentiment Analysis Required
Must detect:
- Very negative (< 0.2) → Escalate immediately
- Negative (0.2-0.4) → Handle carefully, monitor
- Neutral (0.4-0.6) → Standard response
- Positive (0.6-0.8) → Acknowledge positively
- Very positive (> 0.8) → Thank warmly

---

## 📝 Edge Cases Discovered

### 1. Empty or Minimal Messages
**Example:** "agent" (ticket 35)
**Handling:** Treat as explicit human request, escalate

### 2. Profanity in Messages
**Example:** "wtf is going on" (ticket 47)
**Handling:** Don't be offended, but escalate due to anger

### 3. Multiple Issues in One Message
**Example:** Ticket 12 asks about rate limits AND enterprise limits
**Handling:** Address all questions, prioritize by importance

### 4. Positive Feedback with Question
**Example:** "love the update! how do I use X?"
**Handling:** Thank them, then answer question

### 5. Vague Technical Issues
**Example:** "app not working"
**Handling:** Ask clarifying questions before troubleshooting

### 6. Cross-Channel Continuity
**Insight:** Customer might start on email, follow up on WhatsApp
**Handling:** Must track customer across channels using email/phone as identifier

### 7. Emoji-Only Messages
**Example:** "😞" or "👍"
**Handling:** Infer meaning from context, respond appropriately

### 8. Time-Sensitive Issues
**Example:** "urgent client presentation" (ticket 25)
**Handling:** Prioritize, provide fastest solution

---

## 🔧 Prototype Requirements

Based on analysis, our prototype must:

### Core Capabilities
1. **Channel-aware response formatting**
   - Detect channel from metadata
   - Format response appropriately
   - Enforce length limits

2. **Knowledge base search**
   - Semantic search (not just keyword)
   - Return top 3-5 relevant results
   - Handle "no results found" gracefully

3. **Escalation decision logic**
   - Check all escalation triggers
   - Provide clear escalation reason
   - Include full context for human agent

4. **Sentiment analysis**
   - Detect anger, frustration, satisfaction
   - Adjust response tone accordingly
   - Trigger escalation for very negative sentiment

5. **Customer identification**
   - Use email as primary identifier
   - Use phone for WhatsApp
   - Link customer across channels

### Tools Needed
1. `search_knowledge_base(query)` → relevant docs
2. `create_ticket(customer_id, issue, priority, channel)` → ticket_id
3. `get_customer_history(customer_id)` → past interactions
4. `escalate_to_human(ticket_id, reason)` → escalation_id
5. `send_response(ticket_id, message, channel)` → delivery_status
6. `analyze_sentiment(message)` → sentiment_score

---

## 📈 Performance Baseline Targets

Based on ticket analysis:

**Accuracy Targets:**
- How-to questions: 95% success rate
- Feature inquiries: 90% success rate
- Technical troubleshooting: 70% success rate (30% escalate)
- Overall resolution: 73% (matching AI-handleable rate)

**Response Time Targets:**
- Email: < 3 minutes (processing)
- WhatsApp: < 1 minute (processing)
- Web Form: < 2 minutes (processing)

**Escalation Rate Target:**
- Current: 27% (15/55)
- Target: < 20% (with better knowledge base)

**Customer Satisfaction Target:**
- Positive feedback rate: > 85%
- Angry customer rate: < 10%

---

## 🚀 Next Steps

1. **Build Prototype** (4-5 hours)
   - Implement channel-aware formatting
   - Create knowledge base search
   - Build escalation logic
   - Test with sample tickets

2. **Create MCP Server** (3-4 hours)
   - Define all 6 tools
   - Implement tool functions
   - Test tool interactions

3. **Define Agent Skills** (2-3 hours)
   - Knowledge retrieval skill
   - Sentiment analysis skill
   - Escalation decision skill
   - Channel adaptation skill
   - Customer identification skill

4. **Crystallize Requirements** (1-2 hours)
   - Document final spec
   - Create transition checklist
   - Prepare for production phase

---

## 💡 Key Insights Summary

1. **Channel is King:** Response style must match channel expectations
2. **Brevity on WhatsApp:** Long responses will frustrate users
3. **Escalation is Clear:** 27% of tickets have obvious escalation triggers
4. **Knowledge Base is Critical:** 73% resolution depends on good docs
5. **Sentiment Matters:** Angry customers need immediate human attention
6. **Cross-Channel Tracking:** Customers may switch channels mid-conversation

---

**Analysis Complete:** Ready to build prototype! 🚀
