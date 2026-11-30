from enum import Enum
from sqlmodel import Field , SQLModel
from sqlalchemy import DateTime
from datetime import datetime , timezone

class TicketCreate(SQLModel):
        title : str
        description : str

class TicketStatus(str,Enum):
        open = 'open'
        closed = 'closed'


class TicketEdit(SQLModel):
        status : TicketStatus

class Ticket (TicketCreate,table = True):
        __tablename__ = "tickets"
        id : int | None = Field(default=None,primary_key=True)
        status : TicketStatus = Field(default=TicketStatus.open)
        created_at: datetime = Field(
                default_factory=lambda:datetime.now (timezone.utc),
                sa_type= DateTime(timezone=True))

class MessageRole(str,Enum):
        customer = 'customer'
        agent = 'agent'
        assistant = 'assistant'

class MessageCreate (SQLModel):
        role : MessageRole
        body : str

class Messages(MessageCreate,table = True):
        __tablename__ = "messages"
        id : int | None = Field (default=None,primary_key=True)
        ticket_id : int = Field(foreign_key="tickets.id",index=True)
        body : str  = Field (default= None)
        created_at: datetime = Field(
                        default_factory=lambda:datetime.now (timezone.utc),
                        sa_type= DateTime(timezone=True))