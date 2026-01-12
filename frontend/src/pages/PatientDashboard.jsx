import React, { useState, useEffect } from 'react';
import { ShieldCheck, Trash2, Clock, CheckCircle } from 'lucide-react';
import api from '../services/api'; 

export default function PatientDashboard() {
  const [consents, setConsents] = useState([]);
  const [logs, setLogs] = useState([]);
  const [form, setForm] = useState({ facility_id: 'FAC-001', type: 'view', purpose: 'General Checkup' });

  // Load Sarah's data
  useEffect(() => {
    const fetchData = async () => {
      const resC = await api.get('/api/consents/my-consents');
      const resL = await api.get('/api/logs/my-access-logs');
      setConsents(resC.data);
      setLogs(resL.data);
    };
    fetchData();
  }, []);

  const handleGrant = async () => {
    await api.post('/api/consents', form);
    window.location.reload(); // Refresh to show new consent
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
            <label className="text-xs font-bold text-slate-500 uppercase">Facility</label>
            <select className="w-full mt-1 p-3 border rounded-xl" onChange={e => setForm({...form, facility_id: e.target.value})}>
              <option value="FAC-001">Nairobi National Hospital</option>
              <option value="FAC-002">Westlands Community Clinic</option>
            </select>
          </div>
          <div className="flex-1">
            <label className="text-xs font-bold text-slate-500 uppercase">Access Level</label>
            <select className="w-full mt-1 p-3 border rounded-xl" onChange={e => setForm({...form, type: e.target.value})}>
              <option value="view">View Only</option>
              <option value="edit">View & Edit</option>
              <option value="share">View & Share</option>
            </select>
          </div>
          <button onClick={handleGrant} className="bg-blue-600 text-white px-8 py-3 rounded-xl font-bold hover:bg-blue-700">Grant Access</button>
        </div>
      </section>

      {/* Active Consents List */}
      <div className="grid md:grid-cols-2 gap-8">
        <div className="space-y-4">
          <h3 className="font-bold text-slate-700 flex items-center gap-2"><CheckCircle size={18}/> Active Consents</h3>
          {consents.map(c => (
            <div key={c.consent_id} className="bg-white p-4 rounded-xl border flex justify-between items-center">
              <div>
                <p className="font-bold">{c.facility_name}</p>
                <p className="text-xs text-slate-400 uppercase font-bold tracking-tighter">Level: {c.consent_type}</p>
              </div>
              <button className="text-rose-500 hover:bg-rose-50 soft-transition p-2 rounded-lg"><Trash2 size={18}/></button>
            </div>
          ))}
        </div>

        <div className="space-y-4">
          <h3 className="font-bold text-slate-700 flex items-center gap-2"><Clock size={18}/> Recent Access Logs</h3>
          <div className="bg-slate-50 rounded-xl overflow-hidden border">
            {logs.map(log => (
              <div key={log.log_id} className="p-3 border-b text-sm flex justify-between bg-white">
                <span className="font-medium">{log.facility_name}</span>
                <span className={log.result === 'allowed' ? 'text-emerald-600' : 'text-rose-600'}>{log.result.toUpperCase()}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}