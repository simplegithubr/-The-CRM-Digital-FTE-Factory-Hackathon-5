# 🚀 Quick Start Guide - Multi-Channel Customer Success Agent

## Current Status
✅ Backend running on `http://localhost:8001`
✅ Gmail integration fully working
✅ WhatsApp integration ready (needs Twilio credentials)
✅ Web form working
✅ Database connected
✅ AI agent operational

---

## 1️⃣ Test Web Form Channel (Easiest)

### Start Frontend
```bash
cd E:/hk_5/frontend
npm run dev
```

### Test Flow
1. Open browser: `http://localhost:3000`
2. Fill support form:
   - Name: Test User
   - Email: your-email@gmail.com
   - Category: Technical Issue
   - Priority: High
   - Message: "I need help with login"
3. Submit form
4. See AI response on success page
5. Check your email for confirmation

**Expected Result:**
- Ticket created in database
- AI agent generates response
- Email confirmation sent to your address
- Ticket number displayed

---

## 2️⃣ Test Gmail Channel (Email)

### Option A: Send Email to Test
1. Send email to: `sagarkshaikh@gmail.com`
2. Subject: "Support Request - Test"
3. Body: "I need help with my account"
4. Wait 30 seconds
5. Run manual processor:
   ```bash
   cd E:/hk_5/production/channels
   python test_gmail_complete.py
   ```
6. Check inbox for automated reply

### Option B: Test Sending Only
```bash
cd E:/hk_5/production/channels
python test_gmail_send.py
```

**Expected Result:**
- Email received and parsed
- Ticket created in database
- AI agent generates response
- Automated reply sent
- Original email marked as read

---

## 3️⃣ Test WhatsApp Channel (Requires Setup)

### Setup Twilio (One-time)
1. Go to: https://www.twilio.com/console
2. Get your credentials:
   - Account SID
   - Auth Token
   - WhatsApp Sandbox Number

3. Add to `.env`:
   ```bash
   TWILIO_ACCOUNT_SID=AC...
   TWILIO_AUTH_TOKEN=...
   TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
   ```

4. Restart backend:
   ```bash
   cd E:/hk_5/production
   taskkill //F //IM python.exe
   python start_backend_with_agent.py
   ```

### Test Flow
1. Join WhatsApp sandbox (send code to sandbox number)
2. Send message: "I need help with billing"
3. Receive automated AI response
4. Check database for ticket

---

## 🔍 Verify Everything is Working

### Check Backend Health
```bash
curl http://localhost:8001/health
```

### Check Database Connection
```bash
cd E:/hk_5/production/database
python db_connection.py
```

### Check Gmail Connection
```bash
cd E:/hk_5/production/channels
python test_gmail_send.py
```

---

## 📊 Monitor Backend Logs

### View Real-time Logs
```bash
tail -f E:/hk_5/production/backend.log
```

---

## 🐛 Troubleshooting

### Backend Not Starting
```bash
# Check if port 8001 is in use
netstat -ano | grep ":8001"

# Kill process if needed
taskkill //F //PID <pid>

# Restart backend
cd E:/hk_5/production
python start_backend_with_agent.py
```

### Gmail Not Working
```bash
# Re-authenticate
cd E:/hk_5/production/channels
rm token.pickle
python setup_gmail.py
```

---

## 📝 Quick Commands Reference

### Start Services
```bash
# Backend
cd E:/hk_5/production && python start_backend_with_agent.py

# Frontend
cd E:/hk_5/frontend && npm run dev
```

### Test Commands
```bash
# Test Gmail
cd E:/hk_5/production/channels && python test_gmail_send.py

# Test complete flow
cd E:/hk_5/production/channels && python test_gmail_complete.py

# Test backend health
curl http://localhost:8001/health
```

---

## ✅ Success Criteria

Your system is working correctly if:

- ✅ Backend responds to health check
- ✅ Web form creates tickets and sends emails
- ✅ Gmail can send test emails
- ✅ Gmail can receive and reply to emails
- ✅ Database stores tickets with channel metadata
- ✅ AI agent generates appropriate responses
- ✅ Email confirmations are sent automatically

---

**Current Status:** ✅ System is operational and ready for testing!
