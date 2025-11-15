// frontend/src/components/dashboard/Dashboard.jsx
import React, { useState, useEffect } from 'react';
import { Brain, Book, Trophy, TrendingUp, Target, Clock } from 'lucide-react';
import { Navbar } from '../layout/Navbar';
import { HologramContainer } from '../common/HologramContainer';
import { StatsCard } from '../common/StatsCard';
import { NeonButton } from '../common/NeonButton';
import { useNavigate } from 'react-router-dom';
import axios from 'axios';

export const Dashboard = () => {
  const [stats, setStats] = useState(null);
  const [recommendations, setRecommendations] = useState(null);
  const navigate = useNavigate();
  
  useEffect(() => {
    fetchDashboardData();
  }, []);
  
  const fetchDashboardData = async () => {
    try {
      const token = localStorage.getItem('token');
      const headers = { Authorization: `Bearer ${token}` };
      
      const [statsRes, recsRes] = await Promise.all([
        axios.get(`${import.meta.env.VITE_API_URL}/analytics/summary`, { headers }),
        axios.get(`${import.meta.env.VITE_API_URL}/study-plan/daily-recommendations`, { headers })
      ]);
      
      setStats(statsRes.data);
      setRecommendations(recsRes.data);
    } catch (error) {
      console.error('Failed to fetch dashboard data', error);
    }
  };
  
  return (
    <div className="min-h-screen cyber-bg">
      <Navbar />
      
      <div className="container mx-auto px-6 py-8">
        {/* Welcome Section */}
        <HologramContainer title="Neural Command Center">
          <p className="text-neon-cyan terminal-text mb-4">
            Welcome back! Your personalized learning stats are ready.
          </p>
          
          {/* Quick Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
            <StatsCard
              title="Total Questions"
              value={stats?.total_attempts || 0}
              icon={Brain}
              color="pink"
            />
            <StatsCard
              title="Accuracy"
              value={`${stats?.overall_accuracy || 0}%`}
              icon={Target}
              color="cyan"
              trend={5}
            />
            <StatsCard
              title="Topics Covered"
              value={stats?.total_topics || 0}
              icon={Book}
              color="purple"
            />
            <StatsCard
              title="Study Time"
              value={`${Math.round((stats?.total_time_spent || 0) / 60)}m`}
              icon={Clock}
              color="green"
            />
          </div>
          
          {/* Quick Actions */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <NeonButton onClick={() => navigate('/upload')} variant="primary" size="md">
              Upload Content
            </NeonButton>
            <NeonButton onClick={() => navigate('/quiz')} variant="secondary" size="md">
              Start Quiz
            </NeonButton>
            <NeonButton onClick={() => navigate('/chat')} variant="outline" size="md">
              Ask AI
            </NeonButton>
            <NeonButton onClick={() => navigate('/planner')} variant="outline" size="md">
              Study Plan
            </NeonButton>
          </div>
        </HologramContainer>
        
        {/* Today's Recommendations */}
        {recommendations && (
          <HologramContainer title="Today's Focus">
            <div className="space-y-4">
              <div>
                <h3 className="text-neon-pink font-bold mb-2">Recommended Topics:</h3>
                <div className="flex flex-wrap gap-2">
                  {recommendations.focus_topics?.map((topic, i) => (
                    <span key={i} className="px-3 py-1 bg-neon-pink/20 border border-neon-pink rounded-full text-sm">
                      {topic}
                    </span>
                  ))}
                </div>
              </div>
              
              <div>
                <h3 className="text-neon-cyan font-bold mb-2">Suggested Activities:</h3>
                <ul className="space-y-2">
                  {recommendations.recommended_activities?.map((activity, i) => (
                    <li key={i} className="flex items-center text-gray-300">
                      <div className="w-2 h-2 bg-neon-cyan rounded-full mr-3"></div>
                      {activity}
                    </li>
                  ))}
                </ul>
              </div>
              
              <div className="bg-neon-purple/10 border border-neon-purple rounded-lg p-4">
                <p className="text-neon-purple terminal-text italic">
                  💡 {recommendations.motivation}
                </p>
              </div>
            </div>
          </HologramContainer>
        )}
      </div>
    </div>
  );
};