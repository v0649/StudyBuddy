// frontend/src/components/common/LoadingSpinner.jsx
import React from 'react';

export const LoadingSpinner = ({ size = 'md', text = 'Loading...' }) => {
  const sizes = {
    sm: 'w-8 h-8',
    md: 'w-12 h-12',
    lg: 'w-16 h-16'
  };
  
  return (
    <div className="flex flex-col items-center justify-center p-8">
      <div className={`cyber-loader ${sizes[size]}`}></div>
      {text && (
        <p className="mt-4 text-neon-cyan terminal-text animate-pulse">{text}</p>
      )}
    </div>
  );
};