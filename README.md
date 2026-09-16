# AuraHealth AI - Multilingual Healthcare Assistant & Direct Queue Management

## Overview
AuraHealth AI is an IBM Bob-powered healthcare solution designed to enhance healthcare accessibility in rural and underserved areas. It provides simplified, multilingual health information, preventive care awareness, and a direct appointment booking system to eliminate heavy hospital queues.

## Key Features
- **Multilingual Healthcare Assistant**: Answers queries in simple language (English, Hindi, Spanish, Swahili, Tamil).
- **Preventive Care & Awareness Bot**: Provides guidance on maternal & child care, immunization, and disease prevention.
- **Direct Booking & Queue Reduction**: Interactive appointment booking system with real-time token tracking to reduce wait times.
- **Responsible AI Guardrails**: Strict medical disclaimer and non-diagnostic triage system.

## Project Structure
```
aurahealth-ai/
├── backend/
│   ├── app.py              # Main FastAPI application
│   ├── queue_manager.py    # Direct queue & booking logic
│   ├── ai_assistant.py     # Multilingual NLP & Triage handling (IBM Granite / Watsonx)
│   └── requirements.txt    # Python dependencies
├── frontend/
│   ├── index.html          # Clean mobile-first UI
│   ├── app.js              # Frontend logic (Booking & Assistant)
│   └── styles.css          # Styling & Responsive Design
└── README.md               # Project documentation & setup guide
```

## Setup & Execution

### Backend Setup
1. Navigate to backend: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Run FastAPI server: `uvicorn app:app --reload --port 8000`

### Frontend Setup
1. Open `frontend/index.html` in any browser or serve it using a simple HTTP server:
   `python -m http.server 3000` inside `frontend/` directory.

## Alignment
- Healthcare Accessibility
- Digital Inclusion
- Responsible AI
- Queue Reduction & Efficiency
