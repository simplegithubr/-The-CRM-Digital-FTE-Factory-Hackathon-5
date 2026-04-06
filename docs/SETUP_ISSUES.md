# PostgreSQL & WhatsApp Setup Guide

## Issue 1: PostgreSQL Not Running

### Problem
```
psycopg2.OperationalError: connection to server at "localhost" (::1), port 5432 failed
```

### Solution Options:

#### Option A: Install PostgreSQL (Recommended)
1. Download PostgreSQL 16: https://www.postgresql.org/download/windows/
2. Install with default settings
3. Remember the password you set for 'postgres' user
4. Start PostgreSQL service:
   ```bash
   # Check if running
   pg_ctl status
   
   # Or use Windows Services
   services.msc → PostgreSQL → Start
   ```

#### Option B: Use Docker (Alternative)
```bash
docker run -d \
  --name postgres-fte \
  -e POSTGRES_PASSWORD=postgres \
  -e POSTGRES_DB=fte_db \
  -p 5432:5432 \
  postgres:16
```

#### Option C: Use SQLite (Quick Test)
Modify `production/database/db_connection.py` to use SQLite instead:
```python
import sqlite3
# Use SQLite for testing without PostgreSQL
```

### After PostgreSQL is Running:

1. Create database:
```bash
psql -U postgres
CREATE DATABASE fte_db;
\q
```

2. Run migrations:
```bash
cd production/database
python migrate.py
```

---

## Issue 2: WhatsApp Integration

### Current Status
✅ Credentials are configured in `.env`:
- TWILIO_ACCOUNT_SID: your-twilio-account-sid
- TWILIO_AUTH_TOKEN: your-twilio-auth-token
- TWILIO_WHATSAPP_NUMBER: whatsapp:+14155238886

### To Test WhatsApp:

1. **Verify Twilio Account**
```bash
cd production/channels
python test_whatsapp_simple.py +923001234567
# Replace with your actual WhatsApp number
```

2. **Check Twilio Console**
- Login: https://console.twilio.com
- Verify account is active
- Check WhatsApp sandbox status
- Ensure phone number is verified

3. **Join Twilio Sandbox** (If using sandbox)
- Send WhatsApp message to: +1 415 523 8886
- Message: "join <your-sandbox-code>"
- Wait for confirmation

### Common Issues:

**Issue: "Account not active"**
- Solution: Upgrade Twilio account or verify payment method

**Issue: "Invalid phone number"**
- Solution: Use E.164 format: +[country code][number]
- Example: +923001234567 (Pakistan)

**Issue: "Webhook not receiving messages"**
- Solution: Use ngrok for local testing:
  ```bash
  ngrok http 8001
  # Copy HTTPS URL to Twilio webhook settings
  ```

---

## Quick Start (Without PostgreSQL)

If you want to test the system without PostgreSQL:

1. **Use Mock Database Mode**
   - Edit `production/start_backend_with_agent.py`
   - Comment out database connection
   - Use in-memory storage

2. **Start Backend**
   ```bash
   cd production
   python start_backend_with_agent.py
   ```

3. **Start Frontend**
   ```bash
   cd frontend
   npm run dev
   ```

4. **Test Web Form Only**
   - Open: http://localhost:3000
   - Submit support form
   - AI will respond (stored in memory)

---

## Recommended Setup Order:

1. ✅ Frontend & Backend (Already working)
2. ⚠️ PostgreSQL (Install & setup)
3. ✅ Gmail (Already configured)
4. ⚠️ WhatsApp (Verify Twilio account)

---

## Current Working Status:

| Component | Status | Notes |
|-----------|--------|-------|
| Frontend | ✅ Working | New modern design |
| Backend API | ✅ Working | Running on 8001 |
| AI Agent | ✅ Working | OpenRouter GPT-3.5 |
| Gmail | ✅ Working | Authenticated |
| Web Form | ✅ Working | Fully functional |
| PostgreSQL | ❌ Not Running | Needs installation |
| WhatsApp | ⚠️ Ready | Needs Twilio verification |

---

## Next Steps:

1. Install PostgreSQL or use Docker
2. Run database migrations
3. Verify Twilio account for WhatsApp
4. Test all channels end-to-end
