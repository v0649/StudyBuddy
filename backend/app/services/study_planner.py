from typing import List, Dict
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.services.content_generator import content_generator
from app.services.analytics_service import analytics_service
import json

class StudyPlannerService:
    def __init__(self):
        self.content_gen = content_generator
        self.analytics = analytics_service
    
    def generate_study_plan(
        self,
        db: Session,
        user_id: int,
        topics: List[str],
        exam_date: datetime,
        hours_per_day: int = 2,
        include_revision: bool = True
    ) -> Dict:
        """Generate AI-powered personalized study plan"""
        
        # Get user's weak topics
        weak_topics = self.analytics.identify_weak_topics(db, user_id)
        weak_topic_names = [t["topic"] for t in weak_topics]
        
        # Calculate available days
        days_available = (exam_date - datetime.utcnow()).days
        
        if days_available < 1:
            return {"error": "Exam date must be in the future"}
        
        # Generate plan using LLM
        prompt = f"""Create a detailed study plan with the following parameters:
- Topics to cover: {', '.join(topics)}
- Days available: {days_available}
- Daily study hours: {hours_per_day}
- Weak areas (need more focus): {', '.join(weak_topic_names) if weak_topic_names else 'None identified'}
- Include revision cycles: {include_revision}
- Exam date: {exam_date.strftime('%Y-%m-%d')}

Create a day-by-day study schedule in JSON format:
{{
  "plan_overview": {{
    "total_days": {days_available},
    "topics_covered": [],
    "revision_days": 0
  }},
  "daily_schedule": [
    {{
      "day": 1,
      "date": "YYYY-MM-DD",
      "topics": ["Topic 1", "Topic 2"],
      "focus_areas": ["Weak area"],
      "tasks": ["Task 1", "Task 2"],
      "estimated_hours": 2,
      "type": "learning" // or "revision" or "practice"
    }}
  ]
}}

Study Plan:"""
        
        response = self.content_gen._call_llm(prompt, max_tokens=2000)
        
        try:
            plan_data = json.loads(response)
        except:
            # Fallback to simple plan
            plan_data = self._generate_simple_plan(
                topics, days_available, hours_per_day, weak_topic_names
            )
        
        return plan_data
    
    def _generate_simple_plan(
        self,
        topics: List[str],
        days: int,
        hours_per_day: int,
        weak_topics: List[str]
    ) -> Dict:
        """Generate a simple fallback study plan"""
        
        daily_schedule = []
        current_date = datetime.utcnow()
        
        # Allocate more days to weak topics
        topic_days = {}
        remaining_days = days
        
        # 30% of time for weak topics
        weak_days = int(days * 0.3)
        regular_days = days - weak_days
        
        if weak_topics:
            days_per_weak = weak_days // len(weak_topics)
            for topic in weak_topics:
                topic_days[topic] = days_per_weak
        
        other_topics = [t for t in topics if t not in weak_topics]
        if other_topics:
            days_per_regular = regular_days // len(other_topics)
            for topic in other_topics:
                topic_days[topic] = days_per_regular
        
        # Create daily schedule
        day_count = 1
        for topic, allocated_days in topic_days.items():
            for i in range(allocated_days):
                schedule_date = current_date + timedelta(days=day_count - 1)
                
                daily_schedule.append({
                    "day": day_count,
                    "date": schedule_date.strftime('%Y-%m-%d'),
                    "topics": [topic],
                    "focus_areas": ["Understanding concepts", "Practice questions"],
                    "tasks": [
                        f"Read and understand {topic}",
                        f"Make notes on key concepts",
                        f"Complete 10 practice questions"
                    ],
                    "estimated_hours": hours_per_day,
                    "type": "learning" if day_count <= days * 0.7 else "revision"
                })
                day_count += 1
        
        return {
            "plan_overview": {
                "total_days": days,
                "topics_covered": topics,
                "revision_days": int(days * 0.3)
            },
            "daily_schedule": daily_schedule
        }
    
    def generate_revision_schedule(
        self,
        db: Session,
        user_id: int,
        topics: List[str],
        weeks: int = 4
    ) -> Dict:
        """Generate spaced repetition revision schedule"""
        
        # Get topic performance
        topic_performance = self.analytics.get_topic_wise_performance(db, user_id)
        
        # Create revision intervals using spaced repetition
        # Day 1, Day 3, Day 7, Day 14, Day 30
        spaced_intervals = [1, 3, 7, 14, 30]
        
        revision_schedule = []
        current_date = datetime.utcnow()
        
        for topic in topics:
            # Find performance for this topic
            perf = next((t for t in topic_performance if t["topic"] == topic), None)
            
            # Weak topics get more frequent revision
            if perf and perf["accuracy"] < 60:
                intervals = [1, 2, 4, 7, 14]  # More frequent
            else:
                intervals = spaced_intervals
            
            for interval in intervals:
                if interval <= weeks * 7:  # Within the weeks range
                    revision_date = current_date + timedelta(days=interval)
                    revision_schedule.append({
                        "topic": topic,
                        "date": revision_date.strftime('%Y-%m-%d'),
                        "interval_days": interval,
                        "priority": "high" if perf and perf["accuracy"] < 60 else "medium",
                        "tasks": [
                            f"Review notes on {topic}",
                            "Attempt practice questions",
                            "Identify remaining weak areas"
                        ]
                    })
        
        # Sort by date
        revision_schedule.sort(key=lambda x: x["date"])
        
        return {
            "total_revisions": len(revision_schedule),
            "schedule": revision_schedule
        }
    
    def get_daily_recommendations(self, db: Session, user_id: int) -> Dict:
        """Get AI recommendations for today's study session"""
        
        # Get performance summary
        summary = self.analytics.generate_performance_summary(db, user_id)
        weak_topics = self.analytics.identify_weak_topics(db, user_id)
        
        prompt = f"""Based on this student's performance data, provide recommendations for today's study session:

Performance Summary:
- Total attempts: {summary['total_attempts']}
- Overall accuracy: {summary['overall_accuracy']}%
- Topics covered: {', '.join(summary['topics_covered'])}
- Weak topics: {', '.join([t['topic'] for t in weak_topics])}

Provide:
1. What to focus on today (2-3 topics)
2. Recommended activities (specific tasks)
3. Estimated time allocation
4. Motivation message

Format as JSON:
{{
  "focus_topics": ["Topic 1", "Topic 2"],
  "recommended_activities": ["Activity 1", "Activity 2"],
  "time_allocation": {{"Topic 1": 30, "Practice": 20}},
  "motivation": "Keep going message"
}}

Recommendations:"""
        
        response = self.content_gen._call_llm(prompt, max_tokens=500)
        
        try:
            recommendations = json.loads(response)
        except:
            # Fallback recommendations
            recommendations = {
                "focus_topics": [weak_topics[0]["topic"]] if weak_topics else summary["topics_covered"][:2],
                "recommended_activities": [
                    "Review weak areas",
                    "Complete 10 practice questions",
                    "Make summary notes"
                ],
                "time_allocation": {"Study": 45, "Practice": 30, "Review": 15},
                "motivation": "Consistent effort leads to success! Keep practicing."
            }
        
        return recommendations

study_planner = StudyPlannerService()