from fastapi import APIRouter
from app.schemas import ChatRequest, ChatResponse
from app.agent.agent_executor import run_agent

router = APIRouter(tags=["chat"])

@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    answer = run_agent(req.query)
    return ChatResponse(answer=answer)