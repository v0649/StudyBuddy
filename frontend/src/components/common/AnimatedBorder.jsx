// frontend/src/components/common/AnimatedBorder.jsx
import React from 'react';

export const AnimatedBorder = ({ children, className = '' }) => {
  return (
    <div className={`relative ${className}`}>
      <div className="absolute -inset-1 bg-gradient-to-r from-neon-pink via-neon-purple to-neon-cyan rounded-lg blur opacity-75 group-hover:opacity-100 transition duration-1000 animate-pulse-slow"></div>
      <div className="relative bg-cyber-dark rounded-lg">
        {children}
      </div>
    </div>
  );
};