from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from app.api.routes import fact_checks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FACT OR FAKE? API",
    description="Backend fÃ¼r das Fake-News-Lernspiel",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fact_checks.router)

@app.get("/")
def root():
    return {"message": "FACT OR FAKE? API lÃ¤uft!", "docs": "/docs"}
