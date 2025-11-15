# backend/app/routes/quiz.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User, QuizQuestion, QuizAttempt
from app.schemas.quiz import (
    QuizGenerationRequest,
    QuizQuestionResponse,
    QuizAnswerSubmit,
    QuizAttemptResponse
)
from app.routes.auth import get_current_user
from app.services.quiz_generator import quiz_generator
from app.services.adaptive_learning import adaptive_engine

router = APIRouter()

@router.post("/generate")
async def generate_quiz(
    request: QuizGenerationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate quiz questions from text"""
    
    all_questions = []
    
    if "mcq" in request.question_types:
        mcqs = quiz_generator.generate_mcqs(
            request.text,
            num_questions=request.num_questions,
            difficulty=request.difficulty
        )
        
        for mcq in mcqs:
            question = QuizQuestion(
                user_id=current_user.id,
                upload_id=request.upload_id,
                question_text=mcq["question"],
                question_type="mcq",
                options=mcq["options"],
                correct_answer=mcq["correct_answer"],
                topic=mcq.get("topic", "General"),
                difficulty=mcq["difficulty"],
                explanation=mcq.get("explanation", "")
            )
            db.add(question)
            all_questions.append(mcq)
    
    if "short_answer" in request.question_types:
        short_answers = quiz_generator.generate_short_answer(
            request.text,
            num_questions=request.num_questions,
            difficulty=request.difficulty
        )
        
        for sa in short_answers:
            question = QuizQuestion(
                user_id=current_user.id,
                upload_id=request.upload_id,
                question_text=sa["question"],
                question_type="short_answer",
                correct_answer=sa["correct_answer"],
                topic=sa.get("topic", "General"),
                difficulty=sa["difficulty"]
            )
            db.add(question)
            all_questions.append(sa)
    
    if "fill_blank" in request.question_types:
        fill_blanks = quiz_generator.generate_fill_blanks(
            request.text,
            num_questions=request.num_questions,
            difficulty=request.difficulty
        )
        
        for fb in fill_blanks:
            question = QuizQuestion(
                user_id=current_user.id,
                upload_id=request.upload_id,
                question_text=fb["question"],
                question_type="fill_blank",
                correct_answer=fb["correct_answer"],
                topic=fb.get("topic", "General"),
                difficulty=fb["difficulty"]
            )
            db.add(question)
            all_questions.append(fb)
    
    db.commit()
    
    return {"generated_questions": len(all_questions), "questions": all_questions}

@router.get("/questions", response_model=list[QuizQuestionResponse])
async def get_questions(
    topic: str = None,
    difficulty: str = None,
    adaptive: bool = False,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get quiz questions for practice"""
    
    if adaptive:
        # Use adaptive learning to get personalized questions
        question_ids = adaptive_engine.get_personalized_question_pool(
            db, current_user.id, topic
        )
        questions = db.query(QuizQuestion).filter(
            QuizQuestion.id.in_(question_ids)
        ).all()
    else:
        query = db.query(QuizQuestion).filter(QuizQuestion.user_id == current_user.id)
        
        if topic:
            query = query.filter(QuizQuestion.topic == topic)
        if difficulty:
            query = query.filter(QuizQuestion.difficulty == difficulty)
        
        questions = query.limit(10).all()
    
    return questions

@router.post("/submit", response_model=QuizAttemptResponse)
async def submit_answer(
    answer: QuizAnswerSubmit,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Submit quiz answer and get feedback"""
    
    question = db.query(QuizQuestion).filter(
        QuizQuestion.id == answer.question_id,
        QuizQuestion.user_id == current_user.id
    ).first()
    
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    
    # Check answer
    is_correct = answer.user_answer.strip().lower() == question.correct_answer.strip().lower()
    
    # Create attempt record
    attempt = QuizAttempt(
        user_id=current_user.id,
        question_id=question.id,
        user_answer=answer.user_answer,
        is_correct=is_correct,
        time_taken=answer.time_taken,
        difficulty_at_attempt=question.difficulty
    )
    
    db.add(attempt)
    db.commit()
    db.refresh(attempt)
    
    return {
        "id": attempt.id,
        "question_id": question.id,
        "is_correct": is_correct,
        "correct_answer": question.correct_answer,
        "explanation": question.explanation,
        "time_taken": answer.time_taken
    }