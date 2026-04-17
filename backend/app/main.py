from fastapi import FastAPI, Depends
from app.db import SessionLocal
from app.agent.graph import build_graph

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/chat")
def chat(input: str, db=Depends(get_db)):
    graph = build_graph(db)

    result = graph.invoke({"input": input})
    return result