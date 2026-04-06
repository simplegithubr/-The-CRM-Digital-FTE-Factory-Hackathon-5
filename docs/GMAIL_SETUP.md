# Gmail Integration Setup Guide

## ✅ Gmail Credentials Ready

Aapki Gmail credentials file already hai!

---

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Google API Libraries

```bash
cd E:\hk_5\production
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

### Step 2: Run Gmail Setup

```bash
python setup_gmail.py
```

### Step 3: Authenticate

1. Browser window khulega
2. Google account select karo
3. "Allow" click karo permissions ke liye
4. Browser close kar sakte hain

### Step 4: Verify

Script aapke recent emails dikhayega!

---

## 📝 What Happens

1. Script Gmail API se connect karega
2. Browser mein authentication hoga
3. Token save hoga (token.pickle)
4. Recent 5 emails dikhayega
5. Gmail integration ready!

---

## 🔧 Permissions Required

Script yeh permissions mangega:
- Read emails (gmail.readonly)
- Send emails (gmail.send)
- Modify emails (gmail.modify)

---

## ✅ After Setup

Gmail integration ready hoga for:
- Reading customer emails
- Sending responses
- Creating tickets from emails

---

## 🚀 Run Setup Now

```bash
cd E:\hk_5\production
pip install google-api-python-client google-auth-httplib2 google-auth-oauthlib
python setup_gmail.py
```
