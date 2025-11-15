# backend/app/routes/content.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, Upload as UploadModel, Summary, Flashcard
from app.schemas.content import (
    ContentGenerationRequest,
    SummaryResponse,
    FlashcardResponse
)
from app.routes.auth import get_current_user
from app.services.content_generator import content_generator
from app.services.quiz_generator import quiz_generator

router = APIRouter()

@router.post("/generate")
async def generate_content(
    request: ContentGenerationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate various types of content from text"""
    
    results = {}
    
    # Generate summaries
    if "summary" in request.generation_types:
        summary_text = content_generator.generate_summary(request.text, "concise")
        summary = Summary(
            user_id=current_user.id,
            upload_id=request.upload_id,
            title="AI Generated Summary",
            content=summary_text,
            summary_type="concise"
        )
        db.add(summary)
        db.commit()
        db.refresh(summary)
        results["summary"] = summary_text
    
    # Generate notes
    if "notes" in request.generation_types:
        notes_text = content_generator.generate_notes(request.text)
        notes = Summary(
            user_id=current_user.id,
            upload_id=request.upload_id,
            title="AI Generated Notes",
            content=notes_text,
            summary_type="notes"
        )
        db.add(notes)
        db.commit()
        results["notes"] = notes_text
    
    # Generate concepts
    if "concepts" in request.generation_types:
        concepts_text = content_generator.explain_concept(request.text)
        results["concepts"] = concepts_text
    
    # Generate flashcards
    if "flashcards" in request.generation_types:
        # Use quiz generator to create Q&A pairs
        questions = quiz_generator.generate_short_answer(request.text, num_questions=5)
        flashcards_created = []
        
        for q in questions:
            flashcard = Flashcard(
                user_id=current_user.id,
                upload_id=request.upload_id,
                front=q["question"],
                back=q["correct_answer"],
                topic=q.get("topic", "General"),
                difficulty=q.get("difficulty", "medium")
            )
            db.add(flashcard)
            flashcards_created.append({"front": flashcard.front, "back": flashcard.back})
        
        db.commit()
        results["flashcards"] = flashcards_created
    
    return results

@router.get("/summaries", response_model=list[SummaryResponse])
async def get_summaries(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all summaries for user"""
    summaries = db.query(Summary).filter(
        Summary.user_id == current_user.id
    ).order_by(Summary.created_at.desc()).all()
    
    return summaries

@router.get("/flashcards", response_model=list[FlashcardResponse])
async def get_flashcards(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get all flashcards for user"""
    flashcards = db.query(Flashcard).filter(
        Flashcard.user_id == current_user.id
    ).order_by(Flashcard.created_at.desc()).all()
    
    return flashcards