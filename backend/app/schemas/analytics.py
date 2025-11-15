# backend/app/schemas/analytics.py
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime

class AnalyticsResponse(BaseModel):
    id: int
    date: datetime
    topic: Optional[str]
    total_questions: int
    correct_answers: int
    accuracy: float
    avg_time_per_question: float
    difficulty_level: str
    weak_topics: Optional[Dict]
    
    class Config:
        from_attributes = True

class PerformanceSummary(BaseModel):
    total_attempts: int
    overall_accuracy: float
    avg_time: float
    topics_covered: List[str]
    weak_topics: List[Dict]
    improvement_trend: List[Dict]

class WeakTopicPrediction(BaseModel):
    topic: str
    predicted_weakness_score: float
    recommendation: str