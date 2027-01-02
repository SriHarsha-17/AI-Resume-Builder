from fastapi import APIRouter
from services.resume_service import ChatService

chat_router = APIRouter(prefix="/chat")
chat_service = ChatService()

@chat_router.post("")
def chat():
    response = chat_service.ai_chat()
    return {"message": response}