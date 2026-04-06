"""
Simple Backend Server for Testing
Minimal FastAPI server to handle form submissions
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
from datetime import datetime

app = FastAPI()

# CORS - Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SupportFormData(BaseModel):
    name: str
    email: str
    category: str
    priority: str
    message: str

@app.get("/")
def root():
    return {"status": "ok", "service": "TechFlow Support API"}

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "customer-success-fte"
    }

@app.get("/support/form-config")
def get_form_config():
    return {
        "categories": [
            {"value": "technical", "label": "Technical Issue"},
            {"value": "billing", "label": "Billing Question"},
            {"value": "feature", "label": "Feature Request"},
            {"value": "account", "label": "Account Help"},
            {"value": "general", "label": "General Question"}
        ],
        "priorities": [
            {"value": "low", "label": "Low"},
            {"value": "medium", "label": "Medium"},
            {"value": "high", "label": "High"},
            {"value": "critical", "label": "Critical"}
        ]
    }

@app.post("/support/submit")
def submit_support_form(data: SupportFormData):
    # Generate ticket number and submission ID
    ticket_number = f"TMP-{random.randint(10000000, 99999999)}"
    submission_id = f"SUB-{random.randint(10000000, 99999999)}"

    print("\n" + "="*60)
    print("NEW SUPPORT TICKET RECEIVED")
    print("="*60)
    print(f"Ticket Number: {ticket_number}")
    print(f"Submission ID: {submission_id}")
    print(f"Name: {data.name}")
    print(f"Email: {data.email}")
    print(f"Category: {data.category}")
    print(f"Priority: {data.priority}")
    print(f"Message: {data.message}")
    print("="*60 + "\n")

    return {
        "status": "success",
        "message": "Your support request has been received",
        "ticket_number": ticket_number,
        "submission_id": submission_id
    }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("Starting TechFlow Support Backend")
    print("="*60)
    print("Backend URL: http://localhost:8001")
    print("Frontend URL: http://localhost:3000")
    print("\nBackend is ready to receive form submissions!")
    print("="*60 + "\n")

    uvicorn.run(app, host="0.0.0.0", port=8001)
