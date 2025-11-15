# backend/app/schemas/quiz.py
from pydantic import BaseModel
from typing import List, Optional, Dict
from datetime import datetime

class QuizQuestionCreate(BaseModel):
    question_text: str
    question_type: str
    options: Optional[Dict] = None
    correct_answer: str
    topic: Optional[str] = None
    difficulty: str = "medium"
    explanation: Optional[str] = None
    upload_id: Optional[int] = None

class QuizQuestionResponse(BaseModel):
    id: int
    question_text: str
    question_type: str
    options: Optional[Dict]
    topic: Optional[str]
    difficulty: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class QuizAnswerSubmit(BaseModel):
    question_id: int
    user_answer: str
    time_taken: int

class QuizAttemptResponse(BaseModel):
    id: int
    question_id: int
    is_correct: bool
    correct_answer: str
    explanation: Optional[str]
    time_taken: int
    
    class Config:
        from_attributes = True

class QuizGenerationRequest(BaseModel):
    text: str
    num_questions: int = 10
    question_types: List[str] = ["mcq"]
    difficulty: str = "medium"
    upload_id: Optional[int] = None