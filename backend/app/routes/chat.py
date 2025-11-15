# backend/app/routes/chat.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.schemas.chat import ChatRequest, ChatResponse
from app.routes.auth import get_current_user
from app.services.chatbot_service import chatbot_service

router = APIRouter()

@router.post("/message", response_model=ChatResponse)
async def send_message(
    request: ChatRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Send message to AI assistant"""
    return chatbot_service.get_response(
        db,
        current_user.id,
        request.message,
        request.include_context
    )

@router.post("/explain")
async def explain_concept(
    concept: str,
    subject: str = None
):
    """Get concept explanation"""
    return {"explanation": chatbot_service.get_concept_explanation(concept, subject)}

@router.post("/solve")
async def solve_problem(
    problem: str
):
    """Get step-by-step solution"""
    return {"solution": chatbot_service.solve_problem_step_by_step(problem)}

@router.get("/study-tips")
async def get_study_tips(
    topic: str
):
    """Get study tips for a topic"""
    return {"tips": chatbot_service.get_study_tips(topic)}