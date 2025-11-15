// frontend/src/components/auth/Login.jsx
import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { Mail, Lock, Zap } from 'lucide-react';
import { CyberTextInput } from '../common/CyberTextInput';
import { NeonButton } from '../common/NeonButton';
import axios from 'axios';

export const Login = () => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  
  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);
    
    try {
      const response = await axios.post(`${import.meta.env.VITE_API_URL}/auth/login-json`, {
        email,
        password
      });
      
      localStorage.setItem('token', response.data.access_token);
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.detail || 'Login failed');
    } finally {
      setLoading(false);
    }
  };
  
  return (
    <div className="min-h-screen cyber-bg flex items-center justify-center px-4">
      <div className="cyber-grid absolute inset-0 opacity-10"></div>
      
      <div className="w-full max-w-md relative z-10">
        {/* Logo Header */}
        <div className="text-center mb-8 float-animation">
          <Zap className="text-neon-pink mx-auto mb-4" size={64} />
          <h1 className="text-5xl font-audiowide neon-text mb-2">AI StudyBuddy</h1>
          <p className="text-neon-cyan terminal-text">Neural Learning Interface</p>
        </div>
        
        {/* Login Form */}
        <div className="hologram glow-border rounded-xl p-8">
          <h2 className="text-2xl font-orbitron text-center neon-cyan mb-6 uppercase">
            System Access
          </h2>
          
          {error && (
            <div className="bg-red-500/10 border border-red-500 rounded-lg p-3 mb-4">
              <p className="text-red-500 text-sm terminal-text">{error}</p>
            </div>
          )}
          
          <form onSubmit={handleLogin}>
            <CyberTextInput
              label="Email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="user@neural.net"
              icon={Mail}
              required
            />
            
            <CyberTextInput
              label="Password"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              icon={Lock}
              required
            />
            
            <NeonButton
              type="submit"
              variant="primary"
              size="lg"
              className="w-full mt-6"
              disabled={loading}
            >
              {loading ? 'Accessing...' : 'Login'}
            </NeonButton>
          </form>
          
          <div className="mt-6 text-center">
            <p className="text-gray-400 text-sm">
              No account?{' '}
              <Link to="/signup" className="text-neon-cyan hover:text-neon-pink transition-colors">
                Initialize New User
              </Link>
            </p>
          </div>
        </div>
        
        <div className="text-center mt-6 text-gray-500 text-xs terminal-text">
          <p>NEURAL INTERFACE v1.0.0 • SECURE CONNECTION ESTABLISHED</p>
        </div>
      </div>
    </div>
  );
};