from fastapi import FastAPI
from pydantic import BaseModel

from agents.planner import process_request
from memory.memory import Memory

app = FastAPI()

# Memory object
memory = Memory()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "DevOps AI Agent is Running 🚀"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    # Previous conversation
    history = memory.get_messages()

    # Save user message
    memory.add("user", request.message)

    # Get AI response with history
    answer = process_request(request.message, history)

    # Save AI response
    memory.add("assistant", answer)

    return {
        "response": answer,
        "memory": memory.get_messages()
    }