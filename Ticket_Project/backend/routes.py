from fastapi import APIRouter, HTTPException
from models import TicketCreate, TicketStatusUpdate, TicketUpdate
import ticket_db

router = APIRouter()

@router.get("/tickets")
def list_tickets():
    return ticket_db.get_all()

@router.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    ticket = ticket_db.get_by_id(ticket_id)
    return ticket

@router.post("/tickets", status_code=201)
def create_ticket(payload: TicketCreate):
    return ticket_db.create(payload)

@router.patch("/tickets/{ticket_id}")
def update_ticket_status(ticket_id: str, payload: TicketStatusUpdate):
    updated_ticket = ticket_db.update_status(ticket_id, payload)
    return updated_ticket

@router.put("/tickets/{ticket_id}")
def update_ticket(ticket_id: str, payload: TicketUpdate):
    updated_ticket = ticket_db.update_ticket(ticket_id, payload)
    return updated_ticket

@router.delete("/tickets/{ticket_id}", status_code=204)
def delete_ticket(ticket_id: str):
    ticket_db.delete(ticket_id)
    return None
