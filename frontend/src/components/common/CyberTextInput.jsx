// frontend/src/components/common/CyberTextInput.jsx
import React from 'react';

export const CyberTextInput = ({ 
  label, 
  type = 'text', 
  value, 
  onChange, 
  placeholder,
  required = false,
  error,
  icon: Icon
}) => {
  return (
    <div className="mb-4">
      {label && (
        <label className="block text-neon-cyan text-sm font-bold mb-2 uppercase tracking-wide">
          {label}
          {required && <span className="text-neon-pink ml-1">*</span>}
        </label>
      )}
      <div className="relative">
        {Icon && (
          <div className="absolute left-3 top-1/2 transform -translate-y-1/2 text-neon-cyan">
            <Icon size={20} />
          </div>
        )}
        <input
          type={type}
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          required={required}
          className={`
            w-full bg-cyber-darker border-2 rounded-lg px-4 py-3 text-white
            font-cyber focus:outline-none transition-all duration-300
            ${Icon ? 'pl-12' : ''}
            ${error ? 'border-red-500' : 'border-neon-purple/30 focus:border-neon-cyan focus:shadow-neon-cyan'}
          `}
        />
      </div>
      {error && (
        <p className="text-red-500 text-xs mt-1 terminal-text">{error}</p>
      )}
    </div>
  );
};