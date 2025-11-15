// frontend/src/components/layout/Navbar.jsx
import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Home, Upload, BookOpen, Brain, BarChart, Calendar, MessageCircle, LogOut, Zap } from 'lucide-react';
import { NeonButton } from '../common/NeonButton';

export const Navbar = () => {
  const navigate = useNavigate();
  
  const handleLogout = () => {
    localStorage.removeItem('token');
    navigate('/login');
  };
  
  const navItems = [
    { icon: Home, label: 'Dashboard', path: '/dashboard' },
    { icon: Upload, label: 'Upload', path: '/upload' },
    { icon: BookOpen, label: 'Content', path: '/content' },
    { icon: Brain, label: 'Quiz', path: '/quiz' },
    { icon: BarChart, label: 'Analytics', path: '/analytics' },
    { icon: Calendar, label: 'Planner', path: '/planner' },
    { icon: MessageCircle, label: 'Chat', path: '/chat' },
  ];
  
  return (
    <nav className="hologram border-b border-neon-purple/30 sticky top-0 z-50">
      <div className="container mx-auto px-6 py-4">
        <div className="flex items-center justify-between">
          {/* Logo */}
          <Link to="/dashboard" className="flex items-center space-x-2">
            <Zap className="text-neon-pink" size={32} />
            <span className="text-2xl font-audiowide neon-text">AI StudyBuddy</span>
          </Link>
          
          {/* Nav Items */}
          <div className="hidden md:flex space-x-6">
            {navItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className="flex items-center space-x-2 text-gray-300 hover:text-neon-cyan transition-colors"
              >
                <item.icon size={20} />
                <span className="font-orbitron text-sm">{item.label}</span>
              </Link>
            ))}
          </div>
          
          {/* Logout */}
          <NeonButton onClick={handleLogout} variant="outline" size="sm">
            <LogOut size={16} className="inline mr-2" />
            Logout
          </NeonButton>
        </div>
      </div>
    </nav>
  );
};