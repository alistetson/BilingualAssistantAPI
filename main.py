from fastapi import FastAPI ,HTTPException
from pydantic import BaseModel 
from enum import Enum

app = FastAPI()

tickets = []
next_id = 1
class TicketCreate(BaseModel):
        title : str
        description : str
class TicketStatus(str,Enum):
        open = 'open'
        closed = 'closed'
class TicketEdit(BaseModel):
        status : TicketStatus


@app.get('/tickets',status_code=200)
def get_tickets():    
    return {'tickets':tickets}

@app.get('/tickets/{item_id}',status_code=200)
def get_ticket(item_id:int):
        t = find_ticket(item_id)
        return t

def find_ticket(item_id:int):
        for ticket in tickets:
                if (ticket['id'] == item_id):
                       return ticket
        raise HTTPException (status_code= 404,detail='Ticket Not Found')

@app.post('/tickets',status_code= 201)
def create_ticket(body : TicketCreate):
        global next_id
        ticket =  {
        'id':next_id, 
        'title': body.title,
        'status': TicketStatus.open.value,
        'description': body.description}
        tickets.append(ticket)
        next_id += 1
        return ticket

@app.patch('/tickets/{item_id}',status_code= 201)
def update_ticket(item_id:int, body : TicketEdit):
        t = find_ticket(item_id)
        t['status'] = body.status.value
        return t


