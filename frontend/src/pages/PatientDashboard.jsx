import React, { useState, useEffect } from 'react';
import { ShieldCheck, Trash2, Clock, CheckCircle } from 'lucide-react';
import api from '../api'; // Pointing to src/api.js

export default function PatientDashboard() {
  const [consents, setConsents] = useState([]);
  const [logs, setLogs] = useState([]);
  const [form, setForm] = useState({ staff_email: '', type: 'view' });

  // Load patient data on mount
  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      // 1. Get active consents
      const resC = await api.get('/api/consent/my-consents');
      setConsents(resC.data);
      
      // 2. Optional: If you have a logs endpoint (using audit_logs table)
      // const resL = await api.get('/api/logs/my-access-logs');
      // setLogs(resL.data);
    } catch (err) {
      console.error("Failed to fetch dashboard data", err);
    }
  };

  const handleGrant = async () => {
    try {
      if (!form.staff_email) return alert("Please enter a doctor's email");
      await api.post(`/api/consent/grant?staff_email=${form.staff_email}&type=${form.type}`);
      setForm({ ...form, staff_email: '' }); // Reset
      fetchData(); // Refresh list
    } catch (err) {
      alert("Error granting access. Make sure the doctor's email is correct.");
    }
  };

  const handleRevoke = async (consentId) => {
    if (!window.confirm("Are you sure you want to revoke this doctor's access?")) return;
    try {
      await api.post(`/api/consent/revoke/${consentId}`);
      fetchData(); // Refresh list immediately
    } catch (err) {
      alert("Failed to revoke access.");
    }
  };

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-10">
      <header className="flex justify-between items-center">
        <h1 className="text-3xl font-bold text-slate-800">My Privacy Dashboard</h1>
        <div className="bg-emerald-100 text-emerald-700 px-4 py-2 rounded-full flex items-center gap-2">
          <ShieldCheck size={18}/> <span className="text-sm font-bold">Data Protected</span>
        </div>
      </header>

      {/* Grant Consent Form */}
      <section className="bg-white p-6 rounded-2xl border border-slate-200 shadow-sm">
        <h2 className="text-xl font-bold mb-4">Grant New Access</h2>
        <div className="flex gap-4 items-end">
          <div className="flex-1">
            <label className="text-xs font-bold text-slate-500 uppercase">Doctor's Email</label>
            <input 
              type="email"
              placeholder="doctor@hospital.com"
              className="w-full mt-1 p-3 border rounded-xl"
              value={form.staff_email}
              onChange={e => setForm({...form, staff_email: e.target.value})}
            />
          </div>
          <div className="flex-1">
            <label className="text-xs font-bold text-slate-500 uppercase">Access Level</label>
            <select className="w-full mt-1 p-3 border rounded-xl" value={form.type} onChange={e => setForm({...form, type: e.target.value})}>
              <option value="view">View Only</option>
              <option value="edit">View & Edit</option>
            </select>
          </div>
          <button onClick={handleGrant} className="bg-blue-600 text-white px-8 py-3 rounded-xl font-bold hover:bg-blue-700">Grant Access</button>
        </div>
      </section>

      {/* Active Consents List */}
      <div className="grid md:grid-cols-2 gap-8">
        <div className="space-y-4">
          <h3 className="font-bold text-slate-700 flex items-center gap-2"><CheckCircle size={18}/> Active Consents</h3>
          {consents.length === 0 && <p className="text-slate-400 text-sm italic">No doctors currently have access.</p>}
          {consents.map(c => (
            <div key={c.id} className="bg-white p-4 rounded-xl border flex justify-between items-center shadow-sm">
              <div>
                <p className="font-bold">{c.doctor_name}</p>
                <p className="text-xs text-slate-400 uppercase font-bold tracking-tighter">Email: {c.doctor_email}</p>
                <p className="text-xs text-blue-600 font-bold uppercase">Level: {c.access_type}</p>
              </div>
              <button 
                onClick={() => handleRevoke(c.id)}
                className="text-rose-500 hover:bg-rose-50 p-2 rounded-lg transition-colors"
              >
                <Trash2 size={20}/>
              </button>
            </div>
          ))}
        </div>

        {/* Logs Section */}
        <div className="space-y-4">
          <h3 className="font-bold text-slate-700 flex items-center gap-2"><Clock size={18}/> Recent Access Logs</h3>
          <div className="bg-slate-50 rounded-xl overflow-hidden border">
            {logs.length === 0 && <div className="p-4 text-center text-slate-400 text-sm">No recent activity</div>}
            {logs.map((log, index) => (
              <div key={index} className="p-3 border-b text-sm flex justify-between bg-white">
                <span className="font-medium text-slate-700">{log.action}</span>
                <span className="text-slate-400">{new Date(log.timestamp).toLocaleDateString()}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}