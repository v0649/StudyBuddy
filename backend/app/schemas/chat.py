# backend/app/schemas/chat.py
from pydantic import BaseModel
from typing import Optional, Dict
from datetime import datetime

class ChatRequest(BaseModel):
    message: str
    include_context: bool = True

class ChatResponse(BaseModel):
    response: str
    context_used: Optional[Dict] = None
    timestamp: datetime
    
    class Config:
        from_attributes = True