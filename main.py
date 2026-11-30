from fastapi import FastAPI ,HTTPException
from sqlmodel import select

from models import *
from db import SessionDep
from psycopg.rows import dict_row


app = FastAPI()

@app.get('/tickets',status_code=200)
def get_tickets(session : SessionDep):  
        tickets = session.exec(select(Ticket).order_by(Ticket.id)).all()
        if not tickets : 
                return {'tickets':[]}
        return {'tickets':tickets} 

@app.get('/tickets/{item_id}',status_code=200)
def get_ticket(item_id:int,session : SessionDep):
        t = session.get(Ticket,Ticket.id)
        if not t :
                raise HTTPException (status_code=404,detail='Ticket Not Found')
        return t

@app.post('/tickets',status_code= 201)
def create_ticket(body : TicketCreate,session : SessionDep):
        ticket = Ticket.model_validate(body)
        session.add(ticket)
        session.commit()
        session.refresh(ticket)
        return ticket

@app.patch('/tickets/{item_id}',status_code= 200)
def update_ticket(item_id:int, body : TicketEdit,session: SessionDep):
        ticket = session.get(Ticket,Ticket.id)
        if not ticket :
                raise HTTPException (status_code=404,detail='Ticket Not Found')
        ticket.status = body.status
        session.add(ticket)
        session.commit()
        session.refresh(ticket)
        return ticket


