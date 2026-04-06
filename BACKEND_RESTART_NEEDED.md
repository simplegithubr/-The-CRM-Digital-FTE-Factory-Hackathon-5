# Backend Restart Instructions

## Issue: Dashboard showing "No Connection" for PostgreSQL and WhatsApp

### Reason:
Backend server is running OLD code. File has been updated but server needs restart.

### Solution:

#### Step 1: Stop Current Backend
Go to the terminal where backend is running and press:
```
Ctrl + C
```

#### Step 2: Restart Backend
```bash
cd E:/hk_5/production
python start_backend_with_agent.py
```

#### Step 3: Verify New Health Endpoint
In another terminal:
```bash
curl http://localhost:8001/health
```

**You should now see:**
```json
{
  "status": "healthy",
  "timestamp": "2026-04-06T...",
  "service": "customer-success-fte",
  "agent": "connected",
  "database": "connected",        ← NEW
  "gmail": "authenticated",       ← NEW
  "whatsapp": "ready",           ← NEW
  "agent_type": "OpenRouter"     ← NEW
}
```

#### Step 4: Refresh Dashboard
Go to: http://localhost:3000/dashboard

Press F5 or Ctrl+R to refresh

**You should now see:**
- ✅ Backend API Server: Running (GREEN)
- ✅ PostgreSQL Database: Connected (GREEN)
- ✅ Gmail Integration: Authenticated (GREEN)
- ✅ WhatsApp Integration: Ready (GREEN)

---

## Quick Commands:

```bash
# Terminal 1: Restart Backend
cd E:/hk_5/production
python start_backend_with_agent.py

# Terminal 2: Test Health
curl http://localhost:8001/health

# Browser: Refresh Dashboard
http://localhost:3000/dashboard
```

---

**After restart, dashboard will show correct status!**
