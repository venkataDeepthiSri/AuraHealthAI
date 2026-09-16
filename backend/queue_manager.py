from datetime import datetime
import random

class QueueManager:
    def __init__(self):
        self.current_token = 12
        self.booked_tickets = []

    def get_status(self) -> dict:
        return {
            "current_serving_token": f"A-{self.current_token:03d}",
            "average_wait_time_mins": 10,
            "total_waiting": len(self.booked_tickets),
            "departments_available": ["General Medicine", "Pediatrics", "Maternal Care", "Vaccination"]
        }

    def book_slot(self, patient_name: str, phone: str, department: str, preferred_time: str) -> dict:
        token_num = self.current_token + len(self.booked_tickets) + 1
        ticket_id = f"TICK-{random.randint(1000, 9999)}"
        token_code = f"A-{token_num:03d}"
        
        ticket = {
            "ticket_id": ticket_id,
            "token_code": token_code,
            "patient_name": patient_name,
            "phone": phone,
            "department": department,
            "slot_time": preferred_time,
            "booking_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "estimated_wait_mins": (len(self.booked_tickets) + 1) * 10
        }
        self.booked_tickets.append(ticket)
        return ticket
