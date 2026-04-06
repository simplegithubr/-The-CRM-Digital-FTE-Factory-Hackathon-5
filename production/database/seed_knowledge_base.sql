-- Insert Product Documentation into Knowledge Base

-- Article 1: Creating Projects
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Create Your First Project',
    E'To create a new project in TechFlow:\n\n1. Click the "+ New Project" button in the sidebar\n2. Enter a project name and description\n3. Choose a project template (optional):\n   - Software Development\n   - Marketing Campaign\n   - Product Launch\n   - Custom\n4. Click "Create Project"\n\nYour project will be created and you can start adding tasks immediately.',
    'getting-started',
    ARRAY['project', 'getting-started', 'setup']
);

-- Article 2: Inviting Team Members
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Invite Team Members',
    E'To invite team members to your TechFlow workspace:\n\n1. Go to Settings → Team Members\n2. Click "Invite Member"\n3. Enter their email address\n4. Select their role (Admin, Member, or Guest)\n5. Click "Send Invitation"\n\nNote: Free plan allows up to 5 members. Upgrade to Pro for up to 25 members.',
    'getting-started',
    ARRAY['team', 'invite', 'members', 'collaboration']
);

-- Article 3: Creating Tasks
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Create Tasks',
    E'There are two ways to create tasks in TechFlow:\n\nMethod 1: Quick Add\n- Press Ctrl+K (Windows) or Cmd+K (Mac)\n- Type task name and press Enter\n\nMethod 2: Detailed Form\n1. Click "+ New Task" button\n2. Fill in details:\n   - Task name (required)\n   - Description\n   - Assignee\n   - Due date\n   - Priority (Low, Medium, High, Critical)\n   - Labels/Tags\n3. Click "Create Task"',
    'task-management',
    ARRAY['tasks', 'create', 'how-to']
);

-- Article 4: Task Statuses
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'Understanding Task Statuses',
    E'TechFlow uses a default workflow with these statuses:\n\n- Backlog: Not yet started\n- To Do: Ready to work on\n- In Progress: Currently being worked on\n- In Review: Waiting for review\n- Done: Completed\n\nCustom Workflows: Pro and Enterprise plans can create custom statuses to match your team''s workflow.',
    'task-management',
    ARRAY['tasks', 'status', 'workflow']
);

-- Article 5: Recurring Tasks
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Set Up Recurring Tasks',
    E'To create a recurring task:\n\n1. Open a task\n2. Click "Make Recurring"\n3. Choose frequency:\n   - Daily\n   - Weekly (select days)\n   - Monthly (select date)\n   - Custom interval\n4. Set end date (optional)\n5. Click "Save"\n\nTroubleshooting: If recurring tasks don''t appear, check your date filters, ensure the task isn''t archived, and verify you have permission to view the project.',
    'task-management',
    ARRAY['tasks', 'recurring', 'automation']
);

-- Article 6: Time Tracking - Starting Timer
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Track Time on Tasks',
    E'There are two ways to start tracking time:\n\nMethod 1: From Task\n1. Open any task\n2. Click the timer icon\n3. Timer starts automatically\n\nMethod 2: Quick Timer\n- Click the timer in the top navigation\n- Select or search for a task\n- Click "Start Timer"\n\nThe timer will run until you stop it or switch to another task.',
    'time-tracking',
    ARRAY['time', 'timer', 'tracking']
);

-- Article 7: Manual Time Entry
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Add Manual Time Entries',
    E'To manually log time on a task:\n\n1. Open a task\n2. Click "Add Time Entry"\n3. Enter:\n   - Start time\n   - End time (or duration)\n   - Description (optional)\n4. Click "Save"\n\nThis is useful for logging time worked offline or correcting timer entries.',
    'time-tracking',
    ARRAY['time', 'manual', 'entry']
);

-- Article 8: Time Reports
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Generate Time Reports',
    E'Access time reports at Reports → Time Tracking\n\nAvailable reports:\n- Time by team member\n- Time by project\n- Time by task\n- Billable vs non-billable hours\n- Weekly/monthly summaries\n\nTo export: Click "Export" to download as CSV or PDF format.',
    'time-tracking',
    ARRAY['reports', 'time', 'export', 'analytics']
);

-- Article 9: Slack Integration
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Set Up Slack Integration',
    E'To connect TechFlow with Slack:\n\n1. Go to Settings → Integrations\n2. Click "Connect Slack"\n3. Authorize TechFlow in Slack\n4. Choose notification preferences\n\nFeatures:\n- Get task notifications in Slack\n- Create tasks from Slack messages\n- Update task status from Slack\n- Daily digest of your tasks',
    'integrations',
    ARRAY['slack', 'integration', 'notifications']
);

-- Article 10: GitHub Integration
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Set Up GitHub Integration',
    E'To connect TechFlow with GitHub:\n\n1. Go to Settings → Integrations\n2. Click "Connect GitHub"\n3. Authorize TechFlow\n4. Select repositories to sync\n\nFeatures:\n- Link tasks to GitHub issues\n- Auto-update task status from PR status\n- View commits in task timeline\n- Create branches from tasks',
    'integrations',
    ARRAY['github', 'integration', 'development']
);

-- Article 11: Slack Integration Troubleshooting
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'Slack Integration Not Working',
    E'If your Slack integration stopped working:\n\n1. Go to Settings → Integrations\n2. Disconnect Slack\n3. Wait 30 seconds\n4. Reconnect Slack\n5. Reauthorize TechFlow\n6. Check your notification channel settings\n\nIf the issue persists, contact support with your workspace details.',
    'integrations',
    ARRAY['slack', 'troubleshooting', 'technical']
);

-- Article 12: Contact Support
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Contact TechFlow Support',
    E'You can reach TechFlow support through:\n\n- Email: support@techflow.com\n- Live Chat: Available in-app (Pro/Enterprise plans only)\n- Help Center: help.techflow.com\n\nResponse Times:\n- Critical: 1 hour (Enterprise only)\n- High: 4 hours (Pro/Enterprise)\n- Medium: 24 hours (all plans)\n- Low: 48 hours (all plans)',
    'support',
    ARRAY['support', 'contact', 'help']
);

-- Article 13: Pricing Plans
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'TechFlow Pricing Plans',
    E'TechFlow offers three pricing tiers:\n\nFree Plan ($0/month):\n- Up to 5 team members\n- Unlimited projects and tasks\n- Basic integrations\n- Community support\n\nPro Plan ($12/user/month):\n- Up to 25 team members\n- Custom workflows\n- Advanced integrations\n- Priority support (4-hour response)\n- Time tracking reports\n\nEnterprise Plan (Custom pricing):\n- Unlimited team members\n- SSO/SAML authentication\n- Dedicated support (1-hour response)\n- Custom SLA\n- Advanced security features',
    'billing',
    ARRAY['pricing', 'plans', 'billing', 'upgrade']
);

-- Article 14: Export Data
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'How to Export Your Data',
    E'To export data from TechFlow:\n\nFor Time Reports:\n1. Go to Reports → Time Tracking\n2. Select date range and filters\n3. Click "Export"\n4. Choose format (CSV or PDF)\n\nFor Project Data:\n1. Open a project\n2. Click the three-dot menu\n3. Select "Export Project"\n4. Choose format (JSON, CSV, or Excel)\n\nNote: Full data export is available on Pro and Enterprise plans.',
    'general',
    ARRAY['export', 'data', 'backup']
);

-- Article 15: Mobile App
INSERT INTO knowledge_base (title, content, category, tags) VALUES
(
    'TechFlow Mobile App',
    E'TechFlow mobile apps are available for iOS and Android.\n\nFeatures:\n- View and update tasks\n- Start/stop time tracking\n- Receive push notifications\n- Offline mode (sync when online)\n- Quick task creation\n\nDownload:\n- iOS: Search "TechFlow" in App Store\n- Android: Search "TechFlow" in Google Play Store\n\nNote: Mobile app requires TechFlow account. Free plan includes mobile access.',
    'general',
    ARRAY['mobile', 'app', 'ios', 'android']
);
