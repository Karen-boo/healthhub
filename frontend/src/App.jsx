import React, { useState, useEffect } from 'react';
import { Activity, LogOut } from 'lucide-react';

// Import Pages
import Login from './pages/Login';
import PatientDashboard from './pages/PatientDashboard';
import WorkerDashboard from './pages/WorkerDashboard';
import AdminDashboard from './pages/AdminDashboard';

const App = () => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Restore session from local storage
    const token = localStorage.getItem('token');
    const role = localStorage.getItem('role');
    const email = localStorage.getItem('email');

    if (token && role) {
      setUser({ role, email });
    }
    setLoading(false);
  }, []);

  const handleLogout = () => {
    localStorage.clear();
    setUser(null);
  };

  if (loading) return null;

  if (!user) {
    return <Login onLoginSuccess={(userData) => setUser(userData)} />;
  }

  return (
    <div className="min-h-screen bg-slate-50 font-sans">
      {/* Global Navigation */}
      <nav className="bg-white border-b border-slate-200 px-8 py-4 flex justify-between items-center sticky top-0 z-10 shadow-sm">
        <div className="flex items-center gap-2">
          <div className="bg-blue-600 p-1.5 rounded-lg shadow-blue-200 shadow-lg">
            <Activity className="text-white" size={20} />
          </div>
          <span className="font-black text-xl tracking-tight text-slate-800">HealthHub</span>
        </div>

        <div className="flex items-center gap-6">
          <div className="text-right hidden sm:block border-r pr-6 border-slate-200">
            <p className="text-[10px] font-black text-slate-400 uppercase tracking-widest leading-none mb-1">Signed in as</p>
            <p className="font-bold text-slate-700 text-sm">{user.email}</p>
          </div>
          <button 
            onClick={handleLogout}
            className="flex items-center gap-2 bg-slate-100 hover:bg-rose-50 hover:text-rose-600 px-5 py-2.5 rounded-xl font-bold text-xs transition-all uppercase tracking-widest"
          >
            <LogOut size={14} /> Logout
          </button>
        </div>
      </nav>

      {/* Content Area */}
      <main className="animate-in fade-in slide-in-from-bottom-2 duration-700">
        {user.role === 'patient' && <PatientDashboard />}
        {user.role === 'doctor' && <WorkerDashboard />}
        {user.role === 'admin' && <AdminDashboard />}
      </main>
    </div>
  );
};

export default App;
