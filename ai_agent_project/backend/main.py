from fastapi import FastAPI
from pydantic import BaseModel, Field
from backend.manager_agent import smart_manager

app = FastAPI()


class Message(BaseModel):
    role: str
    content: str


class AgentRequest(BaseModel):
    question: str
    document: str | None = None
    history: list[Message] = Field(default_factory=list)


@app.get("/")
def home():
    return {
        "status": "online",
        "message": "Agentic AI backend is running"
    }


@app.post("/agent")
def run_agent(request: AgentRequest):

    history = [
        {
            "role": message.role,
            "content": message.content
        }
        for message in request.history
    ]

    result = smart_manager(
        question=request.question,
        document=request.document,
        history=history
    )

    return {
        "result": result
    }