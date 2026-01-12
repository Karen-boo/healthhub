import React, { useState } from 'react';
import axios from 'axios';
import { ShieldCheck, Search, Activity, Lock, AlertCircle, LogOut, Trash2, Eye } from 'lucide-react';

const api = axios.create({ baseURL: 'http://localhost:8000' });

export default function App() {
  const [auth, setAuth] = useState({ loggedIn: false, role: '', email: '' });
  const [creds, setCreds] = useState({ email: '', password: '' });
  const [search, setSearch] = useState('');
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    setError('');
    const params = new URLSearchParams();
    params.append('username', creds.email);
    params.append('password', creds.password);

    try {
      const res = await api.post('/login', params);
      setAuth({ loggedIn: true, role: res.data.role, email: res.data.email });
    } catch (err) {
      setError("Login failed. Check your email and password.");
    }
  };

  const handleSearch = async () => {
    setError('');
    setResult(null);
    try {
      const res = await api.get(`/patients/search/${search}`);
      setResult(res.data);
    } catch (err) {
      // Catching the "Consent Error" from the backend
      setError(err.response?.data?.detail || "System Error");
    }
  };

  if (!auth.loggedIn) {
    return (
      <div className="min-h-screen bg-slate-100 flex items-center justify-center p-4">
        <div className="bg-white p-10 rounded-[2.5rem] shadow-2xl w-full max-w-md">
          <Activity className="text-blue-600 mx-auto mb-4" size={40} />
          <h1 className="text-3xl font-black text-center mb-8 tracking-tighter">HealthHub Login</h1>
          <form onSubmit={handleLogin} className="space-y-4">
            <input className="w-full p-4 bg-slate-50 border rounded-2xl font-bold" placeholder="Email" onChange={e => setCreds({...creds, email: e.target.value})} />
            <input className="w-full p-4 bg-slate-50 border rounded-2xl font-bold" type="password" placeholder="Password" onChange={e => setCreds({...creds, password: e.target.value})} />
            <button className="w-full bg-slate-900 text-white p-4 rounded-2xl font-black shadow-lg">SIGN IN</button>
          </form>
          {error && <p className="text-red-500 mt-4 text-center font-bold text-sm uppercase">{error}</p>}
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50">
      <nav className="bg-slate-900 text-white p-6 flex justify-between items-center px-12">
        <h1 className="font-black italic text-xl tracking-tighter">HEALTHHUB AFRICA</h1>
        <div className="flex items-center gap-6">
          <span className="text-xs font-bold opacity-60 uppercase">{auth.role} Mode</span>
          <button onClick={() => window.location.reload()} className="bg-rose-600 p-2 rounded-lg"><LogOut size={18}/></button>
        </div>
      </nav>

      <main className="p-10">
        {/* MARY / KAREN STORY */}
        {auth.role === 'admin' && (
          <div className="max-w-5xl mx-auto bg-white p-8 rounded-[2rem] shadow-sm border">
            <h2 className="text-2xl font-black mb-6">System Compliance Monitor (Mary)</h2>
            <div className="bg-slate-900 rounded-2xl overflow-hidden">
               <table className="w-full text-left text-slate-300">
                  <thead className="bg-slate-800 text-[10px] uppercase font-black">
                    <tr><th className="p-4">User</th><th className="p-4">Action</th><th className="p-4">Status</th></tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800">
                    <tr><td className="p-4 font-bold">doctor@hospital.com</td><td className="p-4">Search ID: 12345678</td><td className="p-4 text-emerald-500 font-bold">LOGGED</td></tr>
                    <tr><td className="p-4 font-bold">samuel@patient.com</td><td className="p-4">Revoke Access</td><td className="p-4 text-emerald-500 font-bold">LOGGED</td></tr>
                  </tbody>
               </table>
            </div>
          </div>
        )}

        {/* SARAH / SAMUEL STORY */}
        {auth.role === 'patient' && (
          <div className="max-w-4xl mx-auto space-y-6">
            <div className="bg-blue-600 p-10 rounded-[3rem] text-white shadow-xl">
              <h2 className="text-3xl font-black italic">Samuel Mwangi</h2>
              <p className="opacity-70 text-xs font-bold uppercase mt-1">Data Privacy Dashboard</p>
            </div>
            <div className="bg-white p-8 rounded-[2rem] border">
               <h3 className="text-xl font-black mb-6">My Data Consents</h3>
               <div className="p-6 bg-slate-50 rounded-2xl border flex justify-between items-center">
                  <div>
                    <p className="font-black">HealthHub Clinic</p>
                    <span className="text-[10px] bg-blue-100 text-blue-600 px-2 py-1 rounded font-black uppercase">Type: View, Edit, Share</span>
                  </div>
                  <button className="text-rose-500 hover:bg-rose-50 p-2 rounded-lg"><Trash2/></button>
               </div>
            </div>
          </div>
        )}

        {/* DR. JAMES STORY */}
        {auth.role === 'doctor' && (
          <div className="max-w-3xl mx-auto space-y-6">
            <div className="bg-white p-10 rounded-[2.5rem] border shadow-sm text-center">
              <h2 className="text-2xl font-black mb-6">Registry Search (Dr. James)</h2>
              <div className="flex gap-2">
                <input className="flex-1 p-4 bg-slate-50 border rounded-xl font-bold outline-none" placeholder="Enter National ID (Try 12345678)" value={search} onChange={e => setSearch(e.target.value)} />
                <button onClick={handleSearch} className="bg-blue-600 text-white px-8 rounded-xl font-black shadow-lg"><Search/></button>
              </div>
              {error && <div className="mt-6 p-4 bg-rose-50 text-rose-600 rounded-xl font-bold flex items-center justify-center gap-2 border border-rose-100 italic"><AlertCircle size={18}/> {error}</div>}
            </div>

            {result && (
              <div className="bg-white p-8 rounded-[2.5rem] border-2 border-emerald-500 shadow-xl flex justify-between items-center animate-in zoom-in-95">
                <div>
                  <h3 className="text-2xl font-black">{result.full_name}</h3>
                  <p className="text-emerald-600 font-bold text-xs uppercase tracking-widest flex items-center gap-1"><ShieldCheck size={14}/> Consent Status: {result.consent_status}</p>
                </div>
                <button className="bg-slate-900 text-white px-6 py-3 rounded-xl font-black">VIEW RECORDS</button>
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  );
}