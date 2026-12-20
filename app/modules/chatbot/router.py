from fastapi import APIRouter

from app.modules.chatbot.schemas import ChatRequest, ChatResponse
from app.modules.chatbot.service import ChatbotService


router = APIRouter(prefix="/chatbot", tags=["Chatbot"])


@router.post("", response_model=ChatResponse)
async def chat(data: ChatRequest) -> ChatResponse:
    answer = await ChatbotService().answer(data.message)
    return ChatResponse(answer=answer)
