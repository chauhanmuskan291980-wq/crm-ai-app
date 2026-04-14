from sqlalchemy import Column, Integer, String, Text
from database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcpName = Column(String)
    interactionType = Column(String)
    date = Column(String)
    time = Column(String)
    attendees = Column(Text)
    topics = Column(Text)
    sentiment = Column(String)
    outcomes = Column(Text)
    followUps = Column(Text)