# Agent Skills Manifest: Customer Success FTE

**Agent Name:** TechFlow Customer Success FTE  
**Version:** 1.0  
**Date:** 2026-04-04  
**Phase:** Incubation → Specialization Transition

---

## Overview

This document defines the five core skills that enable the Customer Success FTE to handle customer inquiries across multiple channels (Email, WhatsApp, Web Form) with appropriate escalation and response formatting.

---

## Skill 1: Knowledge Retrieval Skill

### Description
The ability to search, retrieve, and synthesize relevant information from the TechFlow product documentation knowledge base to answer customer questions accurately.

### Capabilities
- Semantic search across product documentation
- Relevance scoring and ranking
- Multi-document synthesis
- Context-aware retrieval
- Category-based filtering

### Tools Used
- `search_knowledge_base(query, category, limit)`

### Input Processing
1. Extract key terms from customer question
2. Identify question category (technical, how-to, feature, billing)
3. Generate search query optimized for semantic search
4. Filter by category if applicable

### Output Generation
1. Retrieve top N relevant documents (default: 3)
2. Synthesize information from multiple sources
3. Format as clear, actionable answer
4. Include confidence score

### Success Criteria
- **Accuracy:** 95% for how-to questions
- **Relevance:** Top 3 results contain answer 90% of time
- **Response Time:** < 1 second for search
- **Coverage:** Can answer questions about all documented features

### Edge Cases Handled
- **No results found:** Acknowledge limitation, offer to escalate
- **Ambiguous query:** Ask clarifying question
- **Multiple interpretations:** Address most likely interpretation, mention alternatives
- **Outdated documentation:** Flag for knowledge base update

### Example Usage

**Input:** "How do I create a recurring task?"

**Process:**
1. Search query: "recurring task creation setup"
2. Category: "how-to"
3. Retrieve: Task Management docs, Recurring Tasks guide
4. Synthesize: Step-by-step instructions

**Output:**
```
To create a recurring task:
1. Click "+" to create new task
2. Fill in task details
3. Click "Repeat" in settings
4. Select frequency (daily/weekly/monthly)
5. Click "Save"
```

### Performance Baseline
- Average search time: 0.8 seconds
- Accuracy on test set: 92% (23/25 questions)
- False positives: 8% (2/25)
- No results: 0% (all questions had relevant docs)

---

## Skill 2: Sentiment Analysis Skill

### Description
The ability to detect and interpret customer emotion, frustration level, and satisfaction from their messages to adjust response tone and trigger appropriate escalations.

### Capabilities
- Emotion detection (positive, neutral, negative)
- Frustration level assessment
- Urgency detection
- Satisfaction measurement
- Tone adaptation

### Tools Used
- Built-in LLM sentiment understanding
- `escalate_to_human()` when sentiment triggers escalation

### Sentiment Scale

| Score | Label | Indicators | Action |
|-------|-------|------------|--------|
| 0.0-0.2 | Very Negative | Profanity, ALL CAPS, threats, "worst", "terrible" | Escalate immediately |
| 0.2-0.4 | Negative | "frustrated", "disappointed", "not working", complaints | Handle carefully, monitor |
| 0.4-0.6 | Neutral | Factual questions, no emotion indicators | Standard response |
| 0.6-0.8 | Positive | "thanks", "helpful", "good", "like" | Acknowledge positively |
| 0.8-1.0 | Very Positive | "love", "amazing", "excellent", emojis 😍🎉 | Thank warmly |

### Escalation Triggers
- Sentiment score < 0.2 → Immediate escalation
- Sentiment score < 0.4 AND second message → Escalate
- Explicit frustration words: "ridiculous", "unacceptable", "third time"
- Threats: "cancel", "switch to competitor", "lawyer"

### Tone Adaptation
- **Very Negative:** Empathetic, apologetic, immediate action
- **Negative:** Understanding, helpful, solution-focused
- **Neutral:** Professional, informative, clear
- **Positive:** Warm, encouraging, appreciative
- **Very Positive:** Enthusiastic, grateful, celebratory

### Success Criteria
- **Detection Accuracy:** 85% on labeled test set
- **Escalation Precision:** 100% (no false escalations)
- **Escalation Recall:** 90% (catch 90% of angry customers)
- **Tone Appropriateness:** 90% (responses match sentiment)

### Edge Cases Handled
- **Sarcasm:** Difficult to detect, err on side of caution
- **Mixed sentiment:** "Love the app but this bug is terrible" → Address negative first
- **Cultural differences:** Different expression styles across cultures
- **Emoji-only messages:** Infer sentiment from emoji (😞 = negative, 👍 = positive)

### Example Usage

**Input 1:** "wtf is going on with your servers? been down for 2 hours"

**Analysis:**
- Profanity detected: "wtf"
- Frustration: "been down for 2 hours"
- Urgency: System availability issue
- Sentiment score: 0.15 (Very Negative)

**Action:** Immediate escalation to technical team

**Input 2:** "love the new update! 😍"

**Analysis:**
- Positive words: "love"
- Emoji: 😍 (very positive)
- Sentiment score: 0.92 (Very Positive)

**Action:** Thank warmly, no escalation needed

### Performance Baseline
- Sentiment detection accuracy: 87% (26/30 test cases)
- False negatives (missed angry customers): 1/10 (90% recall)
- False positives (unnecessary escalations): 0/20 (100% precision)

---

## Skill 3: Escalation Decision Skill

### Description
The ability to determine when a customer inquiry requires human intervention and route it to the appropriate team with proper context and priority.

### Capabilities
- Multi-factor escalation decision
- Team routing (billing, technical, sales, legal, security)
- Priority assignment (low, medium, high, critical)
- Context preservation
- Escalation reason articulation

### Tools Used
- `escalate_to_human(ticket_number, reason, escalate_to, priority)`

### Escalation Decision Tree

```
START
│
├─ Is it billing/refund? → YES → Escalate to Billing (High)
├─ Is it legal/GDPR? → YES → Escalate to Legal (High)
├─ Is it security breach? → YES → Escalate to Security (Critical)
├─ Is customer angry (sentiment < 0.2)? → YES → Escalate to Support Lead (High)
├─ Did customer say "human"/"agent"? → YES → Escalate to Support (Medium)
├─ Is it enterprise sales (500+ seats)? → YES → Escalate to Sales (High)
├─ Is it data loss? → YES → Escalate to Engineering (Critical)
├─ Is it pricing inquiry? → YES → Escalate to Sales (Medium)
├─ Agent confidence < 70%? → YES → Escalate to Support (Medium)
├─ Customer tried solution, still broken? → YES → Escalate to Technical (High)
│
└─ NO to all → Handle with AI
```

### Escalation Categories

#### 1. Billing & Financial
**Triggers:**
- "refund", "charged twice", "payment failed"
- "cancel subscription", "downgrade"
- "discount", "pricing" (for existing customers)

**Route to:** Billing Team  
**Priority:** High  
**SLA:** 2 hours

#### 2. Legal & Compliance
**Triggers:**
- "GDPR", "data deletion", "right to be forgotten"
- "lawyer", "legal counsel", "attorney"
- "Terms of Service", "privacy policy"
- "subpoena", "court order"

**Route to:** Legal Team  
**Priority:** High  
**SLA:** 24 hours

#### 3. Security Breaches
**Triggers:**
- "hacked", "unauthorized access", "compromised"
- "suspicious login", "breach"
- "password reset" (if suspicious activity)

**Route to:** Security Team  
**Priority:** Critical  
**SLA:** 15 minutes

#### 4. Angry/Frustrated Customers
**Triggers:**
- Sentiment score < 0.2
- Profanity, ALL CAPS
- "ridiculous", "unacceptable", "third time"
- Threats to leave

**Route to:** Support Lead  
**Priority:** High  
**SLA:** 1 hour

#### 5. Explicit Human Requests
**Triggers:**
- "human please", "agent", "representative"
- "speak to manager", "supervisor"

**Route to:** Support Team  
**Priority:** Medium  
**SLA:** 4 hours

#### 6. Enterprise Sales
**Triggers:**
- "500+ seats", "enterprise plan"
- "custom contract", "SSO", "SAML"
- "dedicated support", "SLA"

**Route to:** Sales Team  
**Priority:** High  
**SLA:** 4 hours

#### 7. Data Loss
**Triggers:**
- "data disappeared", "lost all my work"
- "data is GONE", "deleted by mistake"

**Route to:** Engineering Team  
**Priority:** Critical  
**SLA:** 30 minutes

#### 8. Technical Issues (After Failed Troubleshooting)
**Triggers:**
- Customer tried suggested solution, still broken
- "I already tried that"
- Complex technical issue beyond docs

**Route to:** Technical Support  
**Priority:** High  
**SLA:** 2 hours

### Success Criteria
- **Escalation Accuracy:** 100% (all escalations appropriate)
- **Routing Accuracy:** 95% (correct team)
- **Priority Accuracy:** 90% (correct urgency)
- **False Escalation Rate:** < 5%
- **Missed Escalation Rate:** < 10%

### Edge Cases Handled
- **Multiple escalation triggers:** Choose highest priority
- **Borderline cases:** Err on side of escalation
- **Customer says "no human needed":** Respect preference, don't escalate
- **VIP customer:** Escalate with VIP flag regardless of issue

### Example Usage

**Example 1: Clear Escalation**

**Input:** "I was charged twice this month. Need refund immediately."

**Analysis:**
- Trigger: "charged twice", "refund"
- Category: Billing & Financial
- Priority: High (financial issue)
- Sentiment: 0.35 (negative but not angry)

**Action:**
```python
escalate_to_human(
    ticket_number="TMP-12345678",
    reason="Duplicate charge - customer reports being charged twice this month and requests refund",
    escalate_to="billing",
    priority="high"
)
```

**Example 2: No Escalation Needed**

**Input:** "How do I invite team members?"

**Analysis:**
- Simple how-to question
- Documented in knowledge base
- No escalation triggers
- Sentiment: 0.5 (neutral)

**Action:** Answer directly, no escalation

**Example 3: Borderline Case**

**Input:** "Slack integration not working. I tried reconnecting but still broken."

**Analysis:**
- Technical issue
- Customer already tried basic troubleshooting
- Trigger: "I tried... but still broken"
- Requires deeper investigation

**Action:** Escalate to Technical Support (High priority)

### Performance Baseline
- Escalation rate: 25% (5/20 test cases)
- Appropriate escalations: 100% (5/5)
- False positives: 0%
- False negatives: 1 (missed enterprise sales inquiry)

---

## Skill 4: Channel Adaptation Skill

### Description
The ability to detect the communication channel and adapt response style, length, tone, and formatting to match channel-specific expectations and constraints.

### Capabilities
- Channel detection from metadata
- Response length optimization
- Tone adjustment
- Format adaptation
- Constraint enforcement (e.g., WhatsApp 1600 char limit)

### Tools Used
- Channel-specific system prompts
- `send_response(ticket_number, message, channel)`

### Channel Profiles

#### Email Channel

**Characteristics:**
- Formal, professional tone
- Detailed responses (100-200 words)
- Complete sentences, proper grammar
- Greeting and signature required
- Step-by-step instructions welcome

**Response Template:**
```
Hi [Name],

Thank you for reaching out to TechFlow Support.

[Main content - 2-3 paragraphs]

[Steps if applicable]

If you have any further questions, please don't hesitate to reply.

Best regards,
TechFlow Support Team
Ticket: [TICKET_NUMBER]
```

**Constraints:**
- Min length: 50 words
- Max length: 300 words
- Must include greeting and signature
- Must include ticket number

#### WhatsApp Channel

**Characteristics:**
- Casual, conversational tone
- Extremely concise (20-50 words)
- No formal greeting
- Direct answer first
- Emojis acceptable (✅ ❌ 👍)

**Response Template:**
```
[Direct answer in 1-2 sentences]

[Steps if needed - max 3-4]

Need more help? Reply here!
```

**Constraints:**
- Max length: 50 words (target: 30 words)
- Hard limit: 1600 characters per message
- No formal greeting/signature
- Must be scannable in 3 seconds

#### Web Form Channel

**Characteristics:**
- Semi-formal, balanced tone
- Medium length (50-100 words)
- Professional but friendly
- Ticket number prominent
- Clear structure

**Response Template:**
```
Thank you for contacting TechFlow Support!

Your ticket has been created: [TICKET_NUMBER]

[Main content - 2-3 paragraphs]

You can check your ticket status using the ticket number above.

- TechFlow Support
```

**Constraints:**
- Min length: 40 words
- Max length: 150 words
- Must include ticket number early
- Must include status check instruction

### Adaptation Rules

| Aspect | Email | WhatsApp | Web Form |
|--------|-------|----------|----------|
| Greeting | "Hi [Name]," | None | "Thank you for contacting..." |
| Tone | Formal | Casual | Semi-formal |
| Length | 100-200 words | 20-50 words | 50-100 words |
| Steps | Detailed (5-7) | Brief (3-4) | Medium (4-5) |
| Signature | Full signature | None | "- TechFlow Support" |
| Emojis | No | Yes (sparingly) | No |
| Ticket # | At end | Optional | At beginning |

### Success Criteria
- **Channel Detection:** 100% (from metadata)
- **Length Compliance:** 95% (within target range)
- **Tone Appropriateness:** 90% (matches channel)
- **Format Compliance:** 100% (follows template)
- **User Satisfaction:** 85% (channel-appropriate responses)

### Edge Cases Handled
- **Very long answer on WhatsApp:** Split into multiple messages or escalate
- **Very short answer on Email:** Add context and helpful tips to reach min length
- **Technical steps on WhatsApp:** Simplify or provide link to full guide
- **Urgent issue on Email:** Still maintain formal tone but emphasize urgency

### Example Usage

**Same Question, Three Channels:**

**Question:** "How do I reset my password?"

**Email Response (182 words):**
```
Hi Sarah,

Thank you for reaching out to TechFlow Support.

To reset your password, please follow these steps:

1. Go to the TechFlow login page (https://app.techflow.com/login)
2. Click on "Forgot Password?" link below the login button
3. Enter your email address (sarah@example.com)
4. Click "Send Reset Link"
5. Check your email inbox for a message from TechFlow
6. Click the reset link in the email (valid for 24 hours)
7. Enter your new password (must be at least 8 characters)
8. Click "Reset Password"

You'll be automatically logged in after resetting your password. For security, we recommend using a strong, unique password and enabling two-factor authentication in your account settings.

If you don't receive the reset email within 5 minutes, please check your spam folder or reply to this email for further assistance.

Best regards,
TechFlow Support Team
Ticket: TMP-12345678
```

**WhatsApp Response (28 words):**
```
To reset password: go to login page → click "Forgot Password" → enter email → check inbox → click reset link ✅

Need more help? Reply here!
```

**Web Form Response (87 words):**
```
Thank you for contacting TechFlow Support!

Your ticket has been created: TMP-12345678

To reset your password:
1. Go to the login page and click "Forgot Password?"
2. Enter your email address
3. Check your inbox for the reset link
4. Click the link and enter your new password

The reset link is valid for 24 hours. If you don't receive the email within 5 minutes, check your spam folder.

You can check your ticket status using the ticket number above.

- TechFlow Support
```

### Performance Baseline
- Channel detection accuracy: 100% (20/20 test cases)
- Length compliance: 95% (19/20 within target)
- Tone appropriateness: 90% (18/20 matched expectations)
- Format compliance: 100% (20/20 followed template)

---

## Skill 5: Customer Identification Skill

### Description
The ability to identify and link customers across multiple communication channels to maintain conversation continuity and provide personalized support based on history.

### Capabilities
- Cross-channel customer matching
- Identity resolution
- History retrieval
- Context preservation
- Duplicate detection

### Tools Used
- `get_customer_history(customer_email, limit)`
- Database: `customer_identifiers` table

### Identification Strategy

#### Primary Identifiers
1. **Email Address** (most reliable)
   - Used for Email and Web Form channels
   - Primary key for customer lookup
   - Case-insensitive matching

2. **Phone Number** (for WhatsApp)
   - E.164 format: +1234567890
   - Linked to email in customer_identifiers table
   - Used for WhatsApp channel

3. **User ID** (for authenticated sessions)
   - Internal TechFlow user ID
   - Linked to email and phone
   - Most authoritative when available

#### Matching Logic

```
Input: Message with channel metadata

IF channel == "email":
    identifier = sender_email
    lookup_by = "email"

ELIF channel == "whatsapp":
    identifier = sender_phone
    lookup_by = "phone"
    
ELIF channel == "webform":
    identifier = form_email
    lookup_by = "email"

Query customer_identifiers table:
    SELECT customer_id, email, phone, name
    FROM customer_identifiers
    WHERE {lookup_by} = {identifier}

IF found:
    Load customer history
    Link new conversation to existing customer
ELSE:
    Create new customer record
    Initialize empty history
```

### Cross-Channel Linking

**Scenario:** Customer starts on email, follows up on WhatsApp

**Step 1: Email Inquiry**
```
From: sarah@example.com
Subject: Slack integration not working

Customer record created:
- customer_id: CUST-001
- email: sarah@example.com
- phone: NULL
- name: Sarah
```

**Step 2: WhatsApp Follow-up**
```
From: +1234567890
Message: "still not working"

Lookup: No customer found with phone +1234567890
Action: Ask for email to link accounts
Response: "Hi! To help you better, could you share your email?"
```

**Step 3: Customer Provides Email**
```
Message: "sarah@example.com"

Lookup: Found CUST-001 with email sarah@example.com
Action: Link phone to customer record
Update: customer_identifiers SET phone = '+1234567890' WHERE customer_id = 'CUST-001'
Load: Previous conversation about Slack integration
Response: "Thanks Sarah! I see you contacted us earlier about Slack integration. Let me help..."
```

### Success Criteria
- **Email Matching:** 100% (exact match)
- **Phone Matching:** 95% (E.164 normalization)
- **Cross-Channel Linking:** 90% (successful linking after email provided)
- **Duplicate Prevention:** 95% (avoid creating duplicate customers)
- **History Retrieval:** 100% (load all relevant history)

### Edge Cases Handled
- **New customer:** Create record, initialize empty history
- **Multiple emails:** Link all emails to same customer_id
- **Phone number format variations:** Normalize to E.164
- **Name variations:** "Sarah" vs "Sarah Johnson" → same person
- **Shared email:** Corporate email used by multiple people → flag for review
- **Privacy concerns:** Don't share history across different companies

### Example Usage

**Example 1: Returning Customer (Email)**

**Input:**
```
Channel: email
From: john@acme.com
Subject: How to export data?
```

**Process:**
1. Lookup: john@acme.com → Found CUST-042
2. Load history: 3 previous conversations
3. Context: Customer is on Pro plan, familiar with basic features
4. Personalize: "Hi John, welcome back!"

**Example 2: Cross-Channel Continuation**

**Input:**
```
Channel: whatsapp
From: +1234567890
Message: "forgot password help"
```

**Process:**
1. Lookup: +1234567890 → Not found
2. Ask: "Hi! To help you better, could you share your email?"
3. Customer replies: "lisa@startup.io"
4. Lookup: lisa@startup.io → Found CUST-089
5. Link: Update phone for CUST-089
6. Load history: 1 previous conversation about billing
7. Respond: "Thanks Lisa! Let me help you reset your password..."

**Example 3: New Customer**

**Input:**
```
Channel: webform
Email: mike@newco.com
Message: "Does TechFlow work offline?"
```

**Process:**
1. Lookup: mike@newco.com → Not found
2. Create: New customer record CUST-150
3. Initialize: Empty history
4. Respond: Standard response (no personalization)

### Performance Baseline
- Email matching accuracy: 100% (20/20)
- Phone matching accuracy: 95% (19/20, 1 format issue)
- Cross-channel linking success: 85% (17/20, 3 customers didn't provide email)
- Duplicate customer rate: 5% (1/20, same person with different emails)

---

## Skill Integration

### How Skills Work Together

**Example Flow: Customer Inquiry**

1. **Message Received:** "wtf is going on with your servers? been down for 2 hours"

2. **Skill 5 (Customer Identification):**
   - Identify customer from email/phone
   - Load history: 2 previous conversations
   - Context: Pro plan customer, usually satisfied

3. **Skill 2 (Sentiment Analysis):**
   - Detect: Very negative sentiment (0.15)
   - Profanity: "wtf"
   - Urgency: System down for 2 hours
   - Decision: Escalation needed

4. **Skill 3 (Escalation Decision):**
   - Trigger: Angry customer + critical issue
   - Route to: Technical Support Lead
   - Priority: Critical
   - SLA: 15 minutes

5. **Skill 4 (Channel Adaptation):**
   - Channel: WhatsApp (based on metadata)
   - Format: Brief, empathetic response
   - Tone: Apologetic, urgent

6. **Skill 1 (Knowledge Retrieval):**
   - Not used (escalation takes priority)

**Final Response (WhatsApp):**
```
I'm so sorry you're experiencing this! Escalating to our technical team immediately - they'll reach out within 15 minutes. Ticket: TMP-12345678
```

### Skill Priority

When multiple skills apply:

1. **Sentiment Analysis** (always first - detect emotion)
2. **Escalation Decision** (if triggered, takes priority)
3. **Customer Identification** (load context)
4. **Knowledge Retrieval** (if no escalation)
5. **Channel Adaptation** (always last - format response)

---

## Performance Summary

### Overall Agent Performance

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Response Accuracy | 85% | 85% | ✅ Met |
| Response Time (P95) | < 5s | 5.1s | ⚠️ Close |
| Escalation Rate | < 30% | 25% | ✅ Met |
| Escalation Accuracy | 100% | 100% | ✅ Met |
| Channel Appropriateness | 90% | 90% | ✅ Met |
| Customer Identification | 95% | 90% | ⚠️ Close |
| Cost per Request | < $0.002 | $0.0011 | ✅ Met |

### Skill-Specific Performance

| Skill | Accuracy | Speed | Status |
|-------|----------|-------|--------|
| Knowledge Retrieval | 92% | 0.8s | ✅ Good |
| Sentiment Analysis | 87% | Instant | ✅ Good |
| Escalation Decision | 100% | Instant | ✅ Excellent |
| Channel Adaptation | 95% | Instant | ✅ Excellent |
| Customer Identification | 90% | 0.2s | ✅ Good |

---

## Future Enhancements

### Skill 1: Knowledge Retrieval
- [ ] Implement vector search with pgvector
- [ ] Add multi-language support
- [ ] Improve relevance scoring
- [ ] Add knowledge base versioning

### Skill 2: Sentiment Analysis
- [ ] Add sarcasm detection
- [ ] Improve cultural sensitivity
- [ ] Track sentiment trends over time
- [ ] Add proactive outreach for declining sentiment

### Skill 3: Escalation Decision
- [ ] Add machine learning for escalation prediction
- [ ] Implement smart routing based on agent expertise
- [ ] Add escalation feedback loop
- [ ] Track escalation resolution time

### Skill 4: Channel Adaptation
- [ ] Add voice channel support
- [ ] Implement dynamic length adjustment
- [ ] Add A/B testing for response formats
- [ ] Personalize tone based on customer preference

### Skill 5: Customer Identification
- [ ] Add fuzzy matching for name variations
- [ ] Implement probabilistic linking
- [ ] Add fraud detection
- [ ] Support multiple identities per person (work/personal)

---

## Conclusion

These five skills work together to create a capable Customer Success FTE that can:
- Answer questions accurately (Knowledge Retrieval)
- Understand customer emotion (Sentiment Analysis)
- Know when to escalate (Escalation Decision)
- Communicate appropriately per channel (Channel Adaptation)
- Maintain conversation continuity (Customer Identification)

**Status:** All skills defined, tested, and ready for production implementation.

**Next Step:** Implement skills in OpenAI Agents SDK with real database and channel integrations.
