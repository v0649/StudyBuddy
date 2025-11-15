# backend/app/routes/analytics.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import User
from app.routes.auth import get_current_user
from app.services.analytics_service import analytics_service
from app.services.adaptive_learning import adaptive_engine

router = APIRouter()

@router.get("/summary")
async def get_performance_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get overall performance summary"""
    return analytics_service.generate_performance_summary(db, current_user.id)

@router.get("/accuracy-trend")
async def get_accuracy_trend(
    days: int = 30,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get accuracy trend over time"""
    return analytics_service.get_accuracy_trend(db, current_user.id, days)

@router.get("/topic-performance")
async def get_topic_performance(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get performance by topic"""
    return analytics_service.get_topic_wise_performance(db, current_user.id)

@router.get("/weak-topics")
async def get_weak_topics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Identify weak topics"""
    return analytics_service.identify_weak_topics(db, current_user.id)

@router.get("/difficulty-progression")
async def get_difficulty_progression(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Track difficulty progression"""
    return analytics_service.get_difficulty_progression(db, current_user.id)

@router.get("/recommendations")
async def get_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get personalized recommendations"""
    return adaptive_engine.recommend_revision_topics(db, current_user.id)