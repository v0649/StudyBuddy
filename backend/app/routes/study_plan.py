# backend/app/routes/study_plan.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from pydantic import BaseModel
from typing import List
from app.database import get_db
from app.models import User, StudyPlan as StudyPlanModel
from app.routes.auth import get_current_user
from app.services.study_planner import study_planner

router = APIRouter()

class StudyPlanRequest(BaseModel):
    topics: List[str]
    exam_date: datetime
    hours_per_day: int = 2
    include_revision: bool = True

@router.post("/generate")
async def generate_study_plan(
    request: StudyPlanRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate personalized study plan"""
    
    plan_data = study_planner.generate_study_plan(
        db,
        current_user.id,
        request.topics,
        request.exam_date,
        request.hours_per_day,
        request.include_revision
    )
    
    # Save to database
    study_plan = StudyPlanModel(
        user_id=current_user.id,
        title=f"Study Plan - {datetime.now().strftime('%Y-%m-%d')}",
        description=f"Plan for {', '.join(request.topics)}",
        plan_data=plan_data,
        start_date=datetime.now(),
        end_date=request.exam_date
    )
    
    db.add(study_plan)
    db.commit()
    db.refresh(study_plan)
    
    return plan_data

@router.get("/daily-recommendations")
async def get_daily_recommendations(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get today's study recommendations"""
    return study_planner.get_daily_recommendations(db, current_user.id)

@router.post("/revision-schedule")
async def create_revision_schedule(
    topics: List[str],
    weeks: int = 4,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generate revision schedule"""
    return study_planner.generate_revision_schedule(db, current_user.id, topics, weeks)