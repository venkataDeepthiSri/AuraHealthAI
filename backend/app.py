from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from ai_assistant import process_health_query
from queue_manager import QueueManager

app = FastAPI(title="AuraHealth AI API", version="1.0.0")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

qm = QueueManager()

class QueryRequest(BaseModel):
    user_id: str
    language: str = "en"
    message: str

class BookingRequest(BaseModel):
    patient_name: str
    phone: str
    department: str
    preferred_time: str

@app.get("/")
def read_root():
    return {"status": "AuraHealth AI API is online", "version": "1.0.0"}

@app.post("/api/chat")
def chat_endpoint(request: QueryRequest):
    response = process_health_query(request.message, request.language)
    return {"status": "success", "response": response}

@app.get("/api/queue/status")
def get_queue_status():
    return qm.get_status()

@app.post("/api/queue/book")
def book_appointment(booking: BookingRequest):
    ticket = qm.book_slot(
        patient_name=booking.patient_name,
        phone=booking.phone,
        department=booking.department,
        preferred_time=booking.preferred_time
    )
    return {"status": "success", "ticket": ticket}
