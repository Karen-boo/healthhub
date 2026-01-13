import React, { useState } from 'react';
import { Lock, Mail } from 'lucide-react';
import api from '../api';

export default function Login({ onLoginSuccess }) {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    
    try {
      // FastAPI OAuth2 expects FormData
      const formData = new FormData();
      formData.append('username', email);
      formData.append('password', password);

      const response = await api.post('/auth/login', formData);
      
      // Save to localStorage so refresh doesn't log you out
      localStorage.setItem('token', response.data.access_token);
      localStorage.setItem('role', response.data.role);
      localStorage.setItem('email', response.data.email);

      onLoginSuccess(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Invalid email or password");
    }
  };

  return (
    <div className="min-h-screen bg-slate-900 flex items-center justify-center p-4">
      <div className="bg-white w-full max-w-md rounded-[2.5rem] p-10 shadow-2xl">
        <div className="text-center mb-8">
          <div className="bg-blue-100 w-16 h-16 rounded-2xl flex items-center justify-center mx-auto mb-4">
            <Lock className="text-blue-600" size={32} />
          </div>
          <h1 className="text-3xl font-black text-slate-800">HealthHub</h1>
          <p className="text-slate-500 font-medium">Secure Portal Access</p>
        </div>

        <form onSubmit={handleSubmit} className="space-y-5">
          <div>
            <label className="text-xs font-black text-slate-400 uppercase ml-2">Email Address</label>
            <div className="relative mt-1">
              <Mail className="absolute left-4 top-4 text-slate-300" size={20} />
              <input 
                type="email"
                required
                className="w-full pl-12 pr-4 py-4 bg-slate-50 border-none rounded-2xl focus:ring-2 focus:ring-blue-500 outline-none font-bold"
                placeholder="samuel@patient.com"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
              />
            </div>
          </div>

          <div>
            <label className="text-xs font-black text-slate-400 uppercase ml-2">Password</label>
            <div className="relative mt-1">
              <Lock className="absolute left-4 top-4 text-slate-300" size={20} />
              <input 
                type="password"
                required
                className="w-full pl-12 pr-4 py-4 bg-slate-50 border-none rounded-2xl focus:ring-2 focus:ring-blue-500 outline-none font-bold"
                placeholder="••••••••"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
            </div>
          </div>

          {error && <p className="text-rose-500 text-sm font-bold text-center">{error}</p>}

          <button type="submit" className="w-full bg-slate-900 text-white py-4 rounded-2xl font-black hover:bg-blue-600 transition-colors shadow-lg">
            SIGN IN
          </button>
        </form>
      </div>
    </div>
  );
}