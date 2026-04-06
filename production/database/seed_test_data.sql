-- Insert Test Customer Data

-- Customer 1: Sarah (Email user)
INSERT INTO customers (primary_email, name, company, plan_type, status, total_tickets, satisfaction_score)
VALUES ('sarah@example.com', 'Sarah Johnson', 'Acme Corp', 'pro', 'active', 3, 4.5);

-- Customer 2: John (WhatsApp user)
INSERT INTO customers (primary_email, name, company, plan_type, status, total_tickets, satisfaction_score)
VALUES ('john@startup.io', 'John Smith', 'Startup Inc', 'free', 'active', 1, 5.0);

-- Customer 3: Lisa (Multi-channel user)
INSERT INTO customers (primary_email, name, company, plan_type, status, total_tickets, satisfaction_score)
VALUES ('lisa@techco.com', 'Lisa Chen', 'TechCo', 'enterprise', 'active', 5, 4.8);

-- Add customer identifiers for cross-channel tracking
INSERT INTO customer_identifiers (customer_id, identifier_type, identifier_value, channel, verified)
SELECT id, 'email', primary_email, 'email', true FROM customers WHERE primary_email = 'sarah@example.com';

INSERT INTO customer_identifiers (customer_id, identifier_type, identifier_value, channel, verified)
SELECT id, 'email', primary_email, 'email', true FROM customers WHERE primary_email = 'john@startup.io';

INSERT INTO customer_identifiers (customer_id, identifier_type, identifier_value, channel, verified)
SELECT id, 'email', primary_email, 'email', true FROM customers WHERE primary_email = 'lisa@techco.com';

INSERT INTO customer_identifiers (customer_id, identifier_type, identifier_value, channel, verified)
SELECT id, 'phone', '+1234567890', 'whatsapp', true FROM customers WHERE primary_email = 'lisa@techco.com';

-- Create a test conversation for Sarah
INSERT INTO conversations (customer_id, subject, status, priority, category, primary_channel, sentiment)
SELECT id, 'How to create recurring tasks?', 'resolved', 'low', 'how-to', 'email', 'positive'
FROM customers WHERE primary_email = 'sarah@example.com';

-- Add messages to Sarah's conversation
INSERT INTO messages (conversation_id, sender_type, channel, content, direction)
SELECT c.id, 'customer', 'email', 'Hi, I need to create a task that repeats every Monday for our weekly team meeting. I cant figure out how to set this up. Can you help?', 'inbound'
FROM conversations c
JOIN customers cu ON c.customer_id = cu.id
WHERE cu.primary_email = 'sarah@example.com';

INSERT INTO messages (conversation_id, sender_type, channel, content, direction)
SELECT c.id, 'agent', 'email', 'Hi Sarah, Thank you for reaching out to TechFlow Support. To create a recurring task: 1. Open a task, 2. Click Make Recurring, 3. Choose frequency: Weekly and select Monday, 4. Click Save. Your task will now repeat every Monday automatically. Best regards, TechFlow Support Team', 'outbound'
FROM conversations c
JOIN customers cu ON c.customer_id = cu.id
WHERE cu.primary_email = 'sarah@example.com';

-- Create a test ticket for Sarah
INSERT INTO tickets (ticket_number, conversation_id, customer_id, subject, description, status, priority, category, channel)
SELECT
    generate_ticket_number(),
    c.id,
    cu.id,
    'How to create recurring tasks?',
    'Customer asking about setting up recurring tasks for weekly meetings',
    'resolved',
    'low',
    'how-to',
    'email'
FROM conversations c
JOIN customers cu ON c.customer_id = cu.id
WHERE cu.primary_email = 'sarah@example.com';
