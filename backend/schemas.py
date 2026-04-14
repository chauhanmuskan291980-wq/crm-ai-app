from pydantic import BaseModel

class InteractionCreate(BaseModel):
    hcpName: str
    interactionType: str
    date: str
    time: str
    attendees: str
    topics: str
    sentiment: str
    outcomes: str
    followUps: str


class Interaction(InteractionCreate):
    id: int

    class Config:
        from_attributes = True