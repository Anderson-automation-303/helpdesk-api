from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

tickets = [] #In memory "database"
ticket_counter = 1

class Ticket(BaseModel):
    issue: str
    priority: str

@app.get("/") # Home route
def home():
    return {"message": "Help Desk API Running"}


# Create ticket
@app.post("/tickets")
def create_ticket(ticket: Ticket):

    global ticket_counter

    new_ticket = {
        "id": ticket_counter,
        "issue": ticket.issue,
        "priority": ticket.priority
    }

    tickets.append(new_ticket)

    ticket_counter += 1

    return {
        "message": "Ticket created",
        "ticket": new_ticket
    }

# Get single ticket
@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    
    return{"error": "Ticket not found"}