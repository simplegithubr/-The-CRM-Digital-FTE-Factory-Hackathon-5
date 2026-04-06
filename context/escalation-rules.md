# TechFlow - Escalation Rules

## When to Escalate to Human Support

The AI Customer Success Agent should escalate tickets to human support agents in the following scenarios:

---

## 1. Critical Priority Issues

**Escalate immediately if:**
- Customer reports complete data loss or system-wide outage
- Security breach or suspected unauthorized access
- Payment processing failures affecting multiple customers
- Service downtime lasting more than 15 minutes

**Examples:**
- "All our data disappeared!"
- "I think someone hacked our account"
- "Your entire platform is down"
- "We cannot access any of our projects"

**Action:** Create high-priority ticket and notify on-call engineer via Slack

---

## 2. Billing & Financial Issues

**Escalate if:**
- Duplicate charges or incorrect billing amounts
- Refund requests over $100
- Enterprise contract negotiations
- Payment method failures after 2 retry attempts
- Subscription cancellation requests (to understand churn reasons)

**Examples:**
- "I was charged twice this month"
- "Need a refund for the annual plan"
- "Want to discuss Enterprise pricing for 200 users"

**Action:** Route to billing team (billing@techflow.com)

---

## 3. Sales & Enterprise Inquiries

**Escalate if:**
- Enterprise plan demo requests
- Custom pricing inquiries for 50+ users
- Partnership or reseller inquiries
- Non-profit or educational discount requests
- Contract negotiations

**Examples:**
- "We are a 200-person company evaluating your Enterprise plan"
- "Need custom pricing for our organization"
- "Interested in becoming a reseller"

**Action:** Route to sales team (sales@techflow.com)

---

## 4. Security & Compliance Questions

**Escalate if:**
- GDPR, HIPAA, or SOC 2 compliance questions
- Data residency requirements
- SSO/SAML setup for Enterprise customers
- Security audit requests
- Penetration testing permission requests
- Data breach notifications (real or suspected phishing)

**Examples:**
- "Need GDPR compliance documentation"
- "How do we set up SSO with Okta?"
- "Can you provide SOC 2 Type II report?"
- "Received email about data breach - is this real?"

**Action:** Route to security team (security@techflow.com)

---

## 5. Technical Issues Beyond AI Capability

**Escalate if:**
- Bug reports that require code investigation
- API authentication failures after basic troubleshooting
- Database or data corruption issues
- Integration failures with third-party services (after basic checks)
- Mobile app crashes with specific error codes
- Performance issues affecting multiple users

**Examples:**
- "API returns 500 errors consistently"
- "Mobile app crashes on iOS 17.2 when adding comments"
- "Duplicate tasks appearing for all team members"
- "Search function extremely slow (10+ seconds)"

**Action:** Route to engineering team via Jira ticket

---

## 6. Account Access Issues

**Escalate if:**
- Password reset emails not received after 3 attempts
- Account locked due to suspicious activity
- Email address change requests (security verification needed)
- Account deletion requests (retention conversation)
- Two-factor authentication lockout

**Examples:**
- "Tried password reset 3 times, no email received"
- "Account locked, cannot log in"
- "Need to change email address on account"

**Action:** Route to account support team

---

## 7. Feature Requests Requiring Product Decision

**Escalate if:**
- Customer requests feature that might be on roadmap
- Multiple customers requesting same feature
- Feature request from Enterprise customer
- Requests that could influence product direction

**Examples:**
- "Need custom fields for tasks - this is blocking our adoption"
- "Can you add Gantt chart view?"
- "Require custom branding on reports for client sharing"

**Action:** Log in product feedback system and notify product team

---

## 8. Angry or Frustrated Customers

**Escalate if:**
- Customer uses aggressive or threatening language
- Customer explicitly requests to speak with manager/human
- Customer mentions legal action or lawyer
- Customer threatens to leave negative reviews
- Multiple failed resolution attempts (3+ back-and-forth)

**Examples:**
- "This is unacceptable! I want to speak to your manager NOW"
- "I will leave 1-star reviews everywhere if this is not fixed"
- "My lawyer will be contacting you"
- Customer repeats same complaint after 3 AI responses

**Action:** Route to senior support agent immediately

---

## 9. Ambiguous or Complex Scenarios

**Escalate if:**
- Cannot determine customer intent after clarification
- Request involves multiple systems or teams
- Requires judgment call on policy exception
- Customer situation does not fit standard workflows

**Examples:**
- "I need help with something but it is complicated"
- Request involves both billing and technical issues
- Customer asks for policy exception

**Action:** Route to general support queue for human review

---

## 10. Positive Feedback & Testimonials

**Escalate (low priority) if:**
- Customer provides glowing feedback or testimonial
- Customer wants to be case study or reference
- Customer mentions recommending to others

**Examples:**
- "Love your product! Happy to be a reference"
- "Can I write a testimonial for your website?"

**Action:** Forward to marketing team (marketing@techflow.com)

---

## DO NOT Escalate

**Handle with AI if:**
- Basic how-to questions covered in documentation
- Password reset (if email system is working)
- General product questions
- Feature explanations
- Navigation help
- Low-priority feature requests
- Positive feedback (just thank them)
- Questions about pricing plans (if not custom/enterprise)
- Time tracking questions
- Task management questions
- Integration setup (if documented)

---

## Escalation Response Template

When escalating, the AI should respond:

**For Critical Issues:**
```
I understand this is urgent. I have immediately escalated your issue to our engineering team. 
A senior support engineer will contact you within 1 hour at [customer_email].

Your escalation ticket number is: [TICKET_ID]

In the meantime, [any immediate workaround if available].
```

**For Non-Critical Issues:**
```
I have escalated your request to our [team name] team. They will review your case and 
respond within [SLA time] at [customer_email].

Your ticket number is: [TICKET_ID]

Is there anything else I can help you with in the meantime?
```

---

## Escalation Metrics to Track

- Escalation rate (target: <25% of total tickets)
- False escalations (AI escalated but could have handled)
- Missed escalations (AI tried to handle but should have escalated)
- Time to escalate (for critical issues: <5 minutes)
- Customer satisfaction after escalation

---

## Notes for AI Agent

- **When in doubt, escalate.** Better to escalate unnecessarily than miss a critical issue.
- **Always provide ticket number** when escalating
- **Set clear expectations** on response time
- **Offer workarounds** if available while customer waits
- **Stay empathetic** - acknowledge frustration before escalating
- **Log escalation reason** for future training
