from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
import models, schemas
from database import SessionLocal, engine

# Initialize database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Enable CORS so your React frontend (localhost:3000) can talk to FastAPI (localhost:8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/log", response_model=schemas.Interaction)
def log_interaction(interaction: schemas.InteractionCreate, db: Session = Depends(get_db)):
    db_interaction = models.Interaction(**interaction.dict())
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction


@app.get("/interactions")
def get_interactions(db: Session = Depends(get_db)):
    return db.query(models.Interaction).all()



@app.post("/chat")
async def chat_endpoint(payload: dict):
    # This must use LangGraph and Groq (gemma2-9b-it) to be accepted [cite: 6, 14]
    query = payload.get("query")
    # TODO: Integrate your LangGraph agent_executor here
    return {"response": "This is a placeholder. Ensure your LangGraph agent is connected!"}