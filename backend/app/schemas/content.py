# backend/app/schemas/content.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class SummaryCreate(BaseModel):
    title: str
    content: str
    summary_type: str = "general"
    upload_id: Optional[int] = None

class SummaryResponse(BaseModel):
    id: int
    title: str
    content: str
    summary_type: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class FlashcardCreate(BaseModel):
    front: str
    back: str
    topic: Optional[str] = None
    difficulty: str = "medium"
    upload_id: Optional[int] = None

class FlashcardResponse(BaseModel):
    id: int
    front: str
    back: str
    topic: Optional[str]
    difficulty: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class ContentGenerationRequest(BaseModel):
    text: str
    upload_id: Optional[int] = None
    generation_types: List[str]  # ["summary", "flashcards", "notes", "concepts"]
