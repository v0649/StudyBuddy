// frontend/src/components/auth/Signup.jsx
import React, { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { Mail, Lock, User, Zap } from 'lucide-react';
import { CyberTextInput } from '../common/CyberTextInput';
import { NeonButton } from '../common/NeonButton';
import axios from 'axios';

export const Signup = () => {
  const [formData, setFormData] = useState({
    email: '',
    username: '',
    full_name: '',
    password: '',
    confirmPassword: ''
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();
  
  const handleChange = (field) => (e) => {
    setFormData({ ...formData, [field]: e.target.value });
  };
  
  const handleSignup = async (e) => {
    e.preventDefault();
    setError('');
    
    if (formData.password !== formData.confirmPassword) {
      setError('Passwords do not match');
      return;
    }
    
    setLoading(true);
    
    try {
      await axios.post(`${import.meta.env.VITE_API_URL}/auth/signup`, {
        email: formData.email,
        username: formData.username,
        full_name: formData.full_name,
        password: formData.password
      });
      
      // Auto login after signup
      const loginResponse = await axios.post(`${import.meta.env.VITE_API_URL}/auth/login-json`, {
        email: formData.email,
        password: formData.password
      });
      
      localStorage.setItem('token', loginResponse.data.access_token);
      navigate('/dashboard');
    } catch (err) {
      setError(err.response?.data?.detail || 'Signup failed');
    } finally {
      setLoading(false);
    }
  };
  
  return (
    <div className="min-h-screen cyber-bg flex items-center justify-center px-4 py-8">
      <div className="cyber-grid absolute inset-0 opacity-10"></div>
      
      <div className="w-full max-w-md relative z-10">
        <div className="text-center mb-8 float-animation">
          <Zap className="text-neon-cyan mx-auto mb-4" size={64} />
          <h1 className="text-4xl font-audiowide neon-text mb-2">Create Account</h1>
          <p className="text-neon-cyan terminal-text">Initialize New Neural Profile</p>
        </div>
        
        <div className="hologram glow-border rounded-xl p-8">
          <h2 className="text-2xl font-orbitron text-center neon-cyan mb-6 uppercase">
            User Registration
          </h2>
          
          {error && (
            <div className="bg-red-500/10 border border-red-500 rounded-lg p-3 mb-4">
              <p className="text-red-500 text-sm terminal-text">{error}</p>
            </div>
          )}
          
          <form onSubmit={handleSignup}>
            <CyberTextInput
              label="Full Name"
              type="text"
              value={formData.full_name}
              onChange={handleChange('full_name')}
              placeholder="John Doe"
              icon={User}
              required
            />
            
            <CyberTextInput
              label="Username"
              type="text"
              value={formData.username}
              onChange={handleChange('username')}
              placeholder="johndoe"
              icon={User}
              required
            />
            
            <CyberTextInput
              label="Email"
              type="email"
              value={formData.email}
              onChange={handleChange('email')}
              placeholder="user@neural.net"
              icon={Mail}
              required
            />
            
            <CyberTextInput
              label="Password"
              type="password"
              value={formData.password}
              onChange={handleChange('password')}
              placeholder="••••••••"
              icon={Lock}
              required
            />
            
            <CyberTextInput
              label="Confirm Password"
              type="password"
              value={formData.confirmPassword}
              onChange={handleChange('confirmPassword')}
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
              {loading ? 'Creating Profile...' : 'Create Account'}
            </NeonButton>
          </form>
          
          <div className="mt-6 text-center">
            <p className="text-gray-400 text-sm">
              Already have an account?{' '}
              <Link to="/login" className="text-neon-cyan hover:text-neon-pink transition-colors">
                Login
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};