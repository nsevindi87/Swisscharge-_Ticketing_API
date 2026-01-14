from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import Enum

class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

def clean_text(value: str) -> str:
    stripped = value.strip()
    if len(stripped) < 3:
        raise ValueError("must contain at least 3 non-space characters")
    return stripped

class TicketTextBase(BaseModel):
    @field_validator("title", "description", check_fields=False)
    @classmethod
    def validate_text_fields(cls, value: str) -> str:
        return clean_text(value)

class TicketCreate(TicketTextBase):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3, max_length=1000)

class TicketStatusUpdate(BaseModel):
    status: TicketStatus

class TicketUpdate(TicketTextBase):
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3, max_length=1000)
    status: TicketStatus

class Ticket(TicketTextBase):
    id: str
    title: str = Field(min_length=3, max_length=100)
    description: str = Field(min_length=3, max_length=1000)
    status: TicketStatus
    created_at: datetime
