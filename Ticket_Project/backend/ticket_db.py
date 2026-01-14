from models import Ticket, TicketCreate, TicketStatus, TicketStatusUpdate, TicketUpdate
from datetime import datetime, timezone
from fastapi import HTTPException
from uuid import uuid4
import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "tickets.json")

def load_from_db() -> list[Ticket]:
    try:
        if not os.path.exists(DATA_PATH):
            return []

        with open(DATA_PATH, "r", encoding="utf-8") as file:
            tickets = json.load(file)

        return [Ticket(**item) for item in tickets]
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error loading tickets from database") from e


def write_to_db(tickets: list[Ticket]) -> None:
    try:
        data = []
        for ticket in tickets:
            item = ticket.model_dump()
            item["created_at"] = ticket.created_at.isoformat().replace("+00:00", "Z")
            item["status"] = ticket.status.value
            data.append(item)

        os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
        with open(DATA_PATH, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error writing tickets to database") from e


def get_all() -> list[Ticket]:
    return load_from_db()


def get_by_id(ticket_id: str) -> Ticket | None:
    tickets = load_from_db()
    for ticket in tickets:
        if ticket.id == ticket_id:
            return ticket
    raise HTTPException(status_code=404, detail=f"Ticket with id {ticket_id} not found")


def create(payload: TicketCreate) -> Ticket:
    tickets = load_from_db()
    new_ticket = Ticket(
        id=str(uuid4()),
        title=payload.title,
        description=payload.description,
        status=TicketStatus.open,
        created_at=datetime.now(timezone.utc),
    )
    tickets.append(new_ticket)
    write_to_db(tickets)
    return new_ticket


def update_status(ticket_id: str, payload: TicketStatusUpdate) -> Ticket:
    tickets = load_from_db()
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:
            updated = ticket.model_copy(update={"status": payload.status})
            tickets[index] = updated
            write_to_db(tickets)
            return updated
    raise HTTPException(status_code=404, detail=f"Ticket with id {ticket_id} not found.")

def update_ticket(ticket_id: str, payload: TicketUpdate) -> Ticket:
    tickets = load_from_db()
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:
            updated = ticket.model_copy(
                update={
                    "title": payload.title,
                    "description": payload.description,
                    "status": payload.status,
                }
            )
            tickets[index] = updated
            write_to_db(tickets)
            return updated
    raise HTTPException(status_code=404, detail=f"Ticket with id {ticket_id} not found.")

def delete(ticket_id: str) -> bool:
    tickets = load_from_db()
    for index, ticket in enumerate(tickets):
        if ticket.id == ticket_id:
            tickets.pop(index)
            write_to_db(tickets)
            return True
    raise HTTPException(status_code=404, detail=f"Ticket with id {ticket_id} not found.")
