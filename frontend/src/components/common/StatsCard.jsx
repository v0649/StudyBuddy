// frontend/src/components/common/StatsCard.jsx
import React from 'react';
import { TrendingUp, TrendingDown } from 'lucide-react';

export const StatsCard = ({ title, value, trend, icon: Icon, color = 'pink' }) => {
  const colors = {
    pink: 'from-neon-pink/20 to-neon-pink/5 border-neon-pink',
    cyan: 'from-neon-cyan/20 to-neon-cyan/5 border-neon-cyan',
    purple: 'from-neon-purple/20 to-neon-purple/5 border-neon-purple',
    green: 'from-green-500/20 to-green-500/5 border-green-500',
  };
  
  return (
    <div className={`
      cyber-card bg-gradient-to-br ${colors[color]} 
      border-2 rounded-xl p-6 transform hover:scale-105 transition-all
    `}>
      <div className="flex items-center justify-between mb-4">
        <div className={`p-3 rounded-lg bg-${color === 'pink' ? 'neon-pink' : color === 'cyan' ? 'neon-cyan' : 'neon-purple'}/10`}>
          {Icon && <Icon size={24} className={`text-${color === 'pink' ? 'neon-pink' : color === 'cyan' ? 'neon-cyan' : 'neon-purple'}`} />}
        </div>
        {trend && (
          <div className={`flex items-center text-sm ${trend > 0 ? 'text-green-500' : 'text-red-500'}`}>
            {trend > 0 ? <TrendingUp size={16} /> : <TrendingDown size={16} />}
            <span className="ml-1">{Math.abs(trend)}%</span>
          </div>
        )}
      </div>
      <h3 className="text-gray-400 text-sm uppercase tracking-wide mb-2">{title}</h3>
      <p className="text-3xl font-bold neon-text">{value}</p>
    </div>
  );
};