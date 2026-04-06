# TechFlow Support Frontend

**Next.js 14 Frontend Application**  
Connects to FastAPI backend for customer support form submission.

---

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ installed
- npm or yarn installed
- FastAPI backend running on `http://localhost:8000`

### Installation

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
# or
yarn install
```

### Running the Application

```bash
# Start development server
npm run dev
# or
yarn dev
```

The application will be available at: **http://localhost:3000**

---

## 🧪 Local Testing Guide

### Step 1: Start FastAPI Backend

Open a **new terminal** and run:

```bash
# Navigate to production directory
cd ../production

# Activate virtual environment (if using)
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Start FastAPI server
uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
```

**Verify backend is running:**
```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "timestamp": "2026-04-03T...",
  "service": "customer-success-fte"
}
```

### Step 2: Start Next.js Frontend

Open a **second terminal** and run:

```bash
# Navigate to frontend directory
cd frontend

# Start Next.js dev server
npm run dev
```

**You should see:**
```
- ready started server on 0.0.0.0:3000, url: http://localhost:3000
- event compiled client and server successfully
```

### Step 3: Open in Browser

1. Open your browser
2. Go to: **http://localhost:3000**
3. You should see the TechFlow Support Form

### Step 4: Test Form Submission

**Fill out the form:**
- **Name:** John Doe
- **Email:** john@example.com
- **Subject:** Test Support Request
- **Category:** Technical Issue
- **Priority:** Medium
- **Message:** "How do I create a recurring task? I need help with this feature."

**Click "Submit Request"**

**Expected Result:**
- Form submits successfully
- Success message appears with ticket number (e.g., `TMP-12345678`)
- You can submit another request

### Step 5: Verify Backend Received Request

Check the FastAPI terminal logs. You should see:
```
INFO:     127.0.0.1:xxxxx - "POST /support/submit HTTP/1.1" 200 OK
```

---

## 📡 API Integration

### API Endpoints Used

The frontend connects to these FastAPI endpoints:

1. **Health Check**
   - `GET /health`
   - Checks if backend is running

2. **Form Configuration**
   - `GET /support/form-config`
   - Loads categories and priorities

3. **Submit Support Form**
   - `POST /support/submit`
   - Submits customer support request

### API Client

Located in: `lib/api.ts`

```typescript
import { api } from '@/lib/api';

// Submit form
const response = await api.submitSupportForm({
  name: 'John Doe',
  email: 'john@example.com',
  message: 'Help needed',
  category: 'technical',
  priority: 'medium'
});
```

---

## 🏗️ Project Structure

```
frontend/
├── app/                      # Next.js 13+ App Router
│   ├── layout.tsx           # Root layout
│   ├── page.tsx             # Home page (support form)
│   ├── page.module.css      # Page styles
│   └── globals.css          # Global styles
│
├── components/              # React components
│   ├── SupportForm.tsx      # Main support form component
│   └── SupportForm.module.css
│
├── lib/                     # Utilities
│   └── api.ts              # API client (connects to FastAPI)
│
├── public/                  # Static assets
│
├── .env.local              # Environment variables
├── next.config.js          # Next.js configuration
├── package.json            # Dependencies
└── tsconfig.json           # TypeScript configuration
```

---

## 🔧 Configuration

### Environment Variables

Edit `.env.local`:

```bash
# API Backend URL
NEXT_PUBLIC_API_URL=http://localhost:8000
```

For production:
```bash
NEXT_PUBLIC_API_URL=https://api.techflow.com
```

### CORS Configuration

The FastAPI backend must allow requests from the frontend.

In `production/api/main.py`, CORS is configured:

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 🧪 Testing Scenarios

### Test Case 1: Successful Submission

**Input:**
- Name: Test User
- Email: test@example.com
- Message: "How do I create a recurring task?"
- Category: Technical
- Priority: Medium

**Expected:**
- ✅ Form submits successfully
- ✅ Success message with ticket number
- ✅ Form resets

### Test Case 2: Validation Errors

**Test 2a: Empty Name**
- Leave name empty
- Fill other fields
- Click Submit
- **Expected:** Error message "Please enter your name"

**Test 2b: Invalid Email**
- Name: Test User
- Email: "not-an-email"
- **Expected:** Error message "Please enter a valid email address"

**Test 2c: Short Message**
- Message: "Help" (less than 10 characters)
- **Expected:** Error message "Message must be at least 10 characters"

### Test Case 3: Backend Connection Error

**Simulate:**
1. Stop the FastAPI backend (Ctrl+C)
2. Try to submit form
3. **Expected:** Error message about connection failure

**Restart backend:**
```bash
uvicorn api.main:app --reload --port 8000
```

### Test Case 4: Multiple Submissions

1. Submit first request
2. Click "Submit Another Request"
3. Fill and submit second request
4. **Expected:** Both submissions successful with different ticket numbers

---

## 🐛 Troubleshooting

### Issue: "Failed to fetch" error

**Cause:** Backend not running or wrong URL

**Solution:**
1. Check backend is running: `curl http://localhost:8000/health`
2. Verify `.env.local` has correct URL
3. Check CORS configuration in backend

### Issue: Form doesn't load

**Cause:** Frontend not started or port conflict

**Solution:**
1. Check terminal for errors
2. Try different port: `npm run dev -- -p 3001`
3. Clear `.next` folder: `rm -rf .next && npm run dev`

### Issue: Categories/Priorities not loading

**Cause:** Backend `/support/form-config` endpoint not working

**Solution:**
1. Test endpoint: `curl http://localhost:8000/support/form-config`
2. Check backend logs for errors
3. Form will use default values if backend fails

### Issue: CORS errors in browser console

**Cause:** Backend not allowing frontend origin

**Solution:**
Add to `production/api/main.py`:
```python
allow_origins=["http://localhost:3000"]
```

---

## 📊 Browser Testing Checklist

- [ ] Form loads successfully
- [ ] All fields visible and editable
- [ ] Categories dropdown populated
- [ ] Priorities dropdown populated
- [ ] Character counter works
- [ ] Validation errors show correctly
- [ ] Submit button shows loading state
- [ ] Success message appears after submission
- [ ] Ticket number displayed
- [ ] "Submit Another Request" button works
- [ ] Form resets after successful submission
- [ ] Error messages clear on retry

---

## 🚀 Production Build

```bash
# Build for production
npm run build

# Start production server
npm start
```

The production build will be optimized and ready for deployment.

---

## 📝 Development Notes

### Hot Reload

Both frontend and backend support hot reload:
- **Frontend:** Changes to `.tsx`, `.ts`, `.css` files auto-reload
- **Backend:** Changes to `.py` files auto-reload (with `--reload` flag)

### API Response Format

**Success Response:**
```json
{
  "status": "success",
  "message": "Your support request has been received",
  "ticket_number": "TMP-12345678",
  "submission_id": "abc-def-ghi"
}
```

**Error Response:**
```json
{
  "detail": "Invalid email format"
}
```

---

## 🔗 Related Documentation

- **Backend API:** `../production/README.md`
- **API Documentation:** http://localhost:8000/docs (when backend running)
- **Complete Project:** `../COMPLETE_DELIVERABLES.md`

---

## 🎯 Next Steps

After local testing:
1. Deploy backend to production
2. Update `NEXT_PUBLIC_API_URL` in `.env.local`
3. Build and deploy frontend
4. Test production deployment

---

**Ready to test! Start both servers and open http://localhost:3000 in your browser.**
