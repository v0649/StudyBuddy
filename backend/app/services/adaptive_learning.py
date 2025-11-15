from typing import List, Dict, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from datetime import datetime, timedelta
from app.models import QuizAttempt, QuizQuestion, Analytics
import numpy as np

class AdaptiveLearningEngine:
    def __init__(self):
        self.difficulty_levels = ["easy", "medium", "hard"]
        self.difficulty_scores = {"easy": 1, "medium": 2, "hard": 3}
    
    def calculate_next_difficulty(
        self, 
        db: Session, 
        user_id: int, 
        topic: str = None,
        window_size: int = 5
    ) -> str:
        """Calculate optimal difficulty for next question based on recent performance"""
        
        # Get recent attempts
        query = db.query(QuizAttempt).filter(QuizAttempt.user_id == user_id)
        
        if topic:
            # Filter by topic through question relationship
            query = query.join(QuizQuestion).filter(QuizQuestion.topic == topic)
        
        recent_attempts = query.order_by(desc(QuizAttempt.attempted_at)).limit(window_size).all()
        
        if not recent_attempts:
            return "easy"  # Start with easy for new users
        
        # Calculate accuracy in recent attempts
        correct_count = sum(1 for attempt in recent_attempts if attempt.is_correct)
        accuracy = correct_count / len(recent_attempts)
        
        # Get current average difficulty
        current_difficulties = [attempt.difficulty_at_attempt for attempt in recent_attempts]
        current_avg_score = np.mean([
            self.difficulty_scores.get(d, 2) for d in current_difficulties
        ])
        
        # Adaptive rules
        if accuracy >= 0.8 and current_avg_score < 3:
            # User performing well, increase difficulty
            return self._get_higher_difficulty(current_difficulties[-1] if current_difficulties else "medium")
        elif accuracy <= 0.4 and current_avg_score > 1:
            # User struggling, decrease difficulty
            return self._get_lower_difficulty(current_difficulties[-1] if current_difficulties else "medium")
        else:
            # Maintain current level
            return current_difficulties[-1] if current_difficulties else "medium"
    
    def _get_higher_difficulty(self, current: str) -> str:
        """Get next higher difficulty level"""
        current_idx = self.difficulty_levels.index(current) if current in self.difficulty_levels else 1
        return self.difficulty_levels[min(current_idx + 1, len(self.difficulty_levels) - 1)]
    
    def _get_lower_difficulty(self, current: str) -> str:
        """Get next lower difficulty level"""
        current_idx = self.difficulty_levels.index(current) if current in self.difficulty_levels else 1
        return self.difficulty_levels[max(current_idx - 1, 0)]
    
    def get_personalized_question_pool(
        self,
        db: Session,
        user_id: int,
        topic: str = None,
        limit: int = 10
    ) -> List[int]:
        """Get question IDs optimized for user's learning level"""
        
        target_difficulty = self.calculate_next_difficulty(db, user_id, topic)
        
        # Get questions at target difficulty
        query = db.query(QuizQuestion).filter(
            QuizQuestion.user_id == user_id,
            QuizQuestion.difficulty == target_difficulty
        )
        
        if topic:
            query = query.filter(QuizQuestion.topic == topic)
        
        # Exclude recently attempted questions (within last 24 hours)
        recent_cutoff = datetime.utcnow() - timedelta(hours=24)
        recent_question_ids = db.query(QuizAttempt.question_id).filter(
            QuizAttempt.user_id == user_id,
            QuizAttempt.attempted_at >= recent_cutoff
        ).all()
        recent_ids = [q[0] for q in recent_question_ids]
        
        if recent_ids:
            query = query.filter(~QuizQuestion.id.in_(recent_ids))
        
        questions = query.limit(limit).all()
        return [q.id for q in questions]
    
    def should_show_hint(self, db: Session, user_id: int, question_id: int) -> bool:
        """Decide if user should get a hint based on their history"""
        
        # Check if user has attempted this question before
        previous_attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_id,
            QuizAttempt.question_id == question_id
        ).count()
        
        if previous_attempts > 0:
            # Has attempted before, probably struggling
            return True
        
        # Check recent performance
        recent_attempts = db.query(QuizAttempt).filter(
            QuizAttempt.user_id == user_id
        ).order_by(desc(QuizAttempt.attempted_at)).limit(5).all()
        
        if not recent_attempts:
            return False
        
        accuracy = sum(1 for a in recent_attempts if a.is_correct) / len(recent_attempts)
        
        return accuracy < 0.5  # Show hints if struggling
    
    def calculate_retention_score(
        self,
        db: Session,
        user_id: int,
        topic: str
    ) -> float:
        """Calculate how well user retains knowledge on a topic"""
        
        # Get all attempts for topic
        attempts = db.query(QuizAttempt).join(QuizQuestion).filter(
            QuizAttempt.user_id == user_id,
            QuizQuestion.topic == topic
        ).order_by(QuizAttempt.attempted_at).all()
        
        if not attempts:
            return 0.0
        
        # Calculate weighted accuracy (recent attempts weighted more)
        weights = np.exp(np.linspace(-1, 0, len(attempts)))
        accuracies = [1 if a.is_correct else 0 for a in attempts]
        
        retention_score = np.average(accuracies, weights=weights)
        return round(retention_score, 2)
    
    def recommend_revision_topics(
        self,
        db: Session,
        user_id: int,
        limit: int = 5
    ) -> List[Dict]:
        """Recommend topics that need revision"""
        
        # Get all topics user has attempted
        topics = db.query(QuizQuestion.topic).join(QuizAttempt).filter(
            QuizAttempt.user_id == user_id
        ).distinct().all()
        
        recommendations = []
        
        for (topic,) in topics:
            if not topic:
                continue
            
            retention = self.calculate_retention_score(db, user_id, topic)
            
            # Get time since last practice
            last_attempt = db.query(QuizAttempt).join(QuizQuestion).filter(
                QuizAttempt.user_id == user_id,
                QuizQuestion.topic == topic
            ).order_by(desc(QuizAttempt.attempted_at)).first()
            
            days_since = (datetime.utcnow() - last_attempt.attempted_at).days if last_attempt else 999
            
            # Priority score: lower retention + more days = higher priority
            priority = (1 - retention) * 0.7 + min(days_since / 30, 1) * 0.3
            
            recommendations.append({
                "topic": topic,
                "retention_score": retention,
                "days_since_practice": days_since,
                "priority": round(priority, 2),
                "recommendation": self._get_recommendation_text(retention, days_since)
            })
        
        # Sort by priority
        recommendations.sort(key=lambda x: x["priority"], reverse=True)
        
        return recommendations[:limit]
    
    def _get_recommendation_text(self, retention: float, days: int) -> str:
        """Generate recommendation text"""
        if retention < 0.4:
            return "⚠️ Urgent: Needs immediate revision"
        elif retention < 0.6:
            return "⚡ Practice recommended soon"
        elif days > 7:
            return "📅 Time for revision"
        else:
            return "✅ Keep practicing regularly"

adaptive_engine = AdaptiveLearningEngine()