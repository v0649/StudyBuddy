// frontend/src/components/common/NeonCard.jsx
import React from 'react';

export const NeonCard = ({ children, className = '', glowing = true }) => {
  return (
    <div className={`
      cyber-card hologram rounded-lg p-6
      ${glowing ? 'glow-border' : 'border border-neon-purple/30'}
      ${className}
    `}>
      {children}
    </div>
  );
};