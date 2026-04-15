from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from models import Interaction
import models
import schemas
from database import SessionLocal, engine
import models
from ai.agent import run_agent

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/log")
def log_interaction(interaction: schemas.InteractionCreate, db: Session = Depends(get_db)):
    print(interaction.dict())

    db_interaction = Interaction(**interaction.dict())  # ✅ FIXED
    db.add(db_interaction)
    db.commit()
    db.refresh(db_interaction)
    return db_interaction


@app.get("/interactions")
def get_interactions(db: Session = Depends(get_db)):
    return db.query(Interaction).all()  # ✅ FIXED


@app.post("/chat")
async def chat_endpoint(payload: dict):
    query = payload.get("query")
    result = run_agent(query)
    return result