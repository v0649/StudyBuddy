// frontend/src/components/common/HologramContainer.jsx
import React from 'react';

export const HologramContainer = ({ children, title }) => {
  return (
    <div className="hologram rounded-xl p-8 mb-6 relative overflow-hidden">
      {title && (
        <>
          <h2 className="text-3xl font-audiowide neon-text mb-6 uppercase">{title}</h2>
          <div className="neon-line mb-6"></div>
        </>
      )}
      {children}
    </div>
  );
};