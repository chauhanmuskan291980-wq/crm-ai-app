from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models, schemas

app = FastAPI()

# Create tables
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/log")
def log_interaction(interaction: schemas.InteractionCreate, db: Session = Depends(get_db)):
    # Standard structured form logging
    new_log = models.Interaction(**interaction.dict())
    db.add(new_log)
    db.commit()
    return {"status": "success", "message": "Interaction saved"}

@app.post("/chat")
async def chat_with_agent(payload: dict):
    query = payload.get("query")
    # Invoke the LangGraph agent [cite: 61]
    response = agent_executor.invoke({"messages": [("user", query)]})
    return {"response": response["messages"][-1].content}