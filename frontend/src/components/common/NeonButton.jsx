// frontend/src/components/common/NeonButton.jsx
import React from 'react';

export const NeonButton = ({ 
  children, 
  onClick, 
  variant = 'primary', 
  size = 'md',
  disabled = false,
  type = 'button',
  className = '' 
}) => {
  const baseStyles = 'cyber-button relative font-orbitron font-bold uppercase tracking-wider transition-all duration-300 overflow-hidden';
  
  const variants = {
    primary: 'bg-gradient-to-r from-neon-pink to-neon-purple text-white border-2 border-neon-pink hover:shadow-neon-pink',
    secondary: 'bg-gradient-to-r from-neon-cyan to-neon-blue text-cyber-dark border-2 border-neon-cyan hover:shadow-neon-cyan',
    outline: 'bg-transparent border-2 border-neon-cyan text-neon-cyan hover:bg-neon-cyan hover:text-cyber-dark',
    ghost: 'bg-transparent text-neon-pink hover:bg-neon-pink/10'
  };
  
  const sizes = {
    sm: 'px-4 py-2 text-xs',
    md: 'px-6 py-3 text-sm',
    lg: 'px-8 py-4 text-base'
  };
  
  return (
    <button
      type={type}
      onClick={onClick}
      disabled={disabled}
      className={`${baseStyles} ${variants[variant]} ${sizes[size]} ${className} ${disabled ? 'opacity-50 cursor-not-allowed' : ''}`}
    >
      <span className="relative z-10">{children}</span>
    </button>
  );
};