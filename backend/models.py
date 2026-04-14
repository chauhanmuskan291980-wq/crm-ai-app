from sqlalchemy import Column, Integer, String, Text, Date, Time
from database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String) 
    interaction_type = Column(String)  
    date = Column(Date)  
    time = Column(Time) 
    attendees = Column(Text)  
    topics_discussed = Column(Text)  
    sentiment = Column(String) 
    outcomes = Column(Text)  
    follow_up_actions = Column(Text) 
    summary = Column(Text)  