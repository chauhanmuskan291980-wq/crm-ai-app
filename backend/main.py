from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend running"}

@app.post("/log")
def log_interaction(data: dict):
    # save to DB
    return {"status": "saved"}

@app.get("/interactions")
def get_interactions():
    return []

@app.put("/edit/{id}")
def edit_interaction(id: int, data: dict):
    return {"status": "updated"}