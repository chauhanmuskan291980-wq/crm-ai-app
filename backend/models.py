from sqlalchemy import Column, Integer, String, Text
from database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True)
    doctor_name = Column(String)
    notes = Column(Text)
    summary = Column(Text)