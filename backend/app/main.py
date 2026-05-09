from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.services.orchestrator import process_query

# Create FastAPI app
app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request schema
class Query(BaseModel):
    question: str

# Home route
@app.get("/")
def home():

    return {
        "message": "Backend Running"
    }

# Chat route
@app.post("/chat")
def chat(query: Query):

    response = process_query(
        query.question
    )

    return {
        "response": response
    }