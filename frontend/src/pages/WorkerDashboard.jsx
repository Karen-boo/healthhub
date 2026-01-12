import React, { useState } from 'react';
import { Search, Lock, UserCheck } from 'lucide-react';
import api from '../services/api';

export default function WorkerDashboard() {
  const [id, setId] = useState('');
  const [patient, setPatient] = useState(null);
  const [error, setError] = useState('');

  const handleSearch = async () => {
    setError('');
    setPatient(null);
    try {
      const res = await api.get(`/api/patients/search/${id}`);
      setPatient(res.data);
    } catch (err) {
      setError(err.response?.data?.detail || "Access Denied: No valid consent found.");
    }
  };

  return (
    <div className="p-8 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold text-slate-800 mb-8">Registry Access</h1>
      
      <div className="bg-white p-8 rounded-[2rem] shadow-xl border border-slate-100">
        <div className="flex gap-4">
          <div className="relative flex-1">
            <Search className="absolute left-4 top-4 text-slate-400" />
            <input 
              className="w-full pl-12 pr-4 py-4 bg-slate-50 border-none rounded-2xl font-bold text-lg" 
              placeholder="Enter National ID (e.g., 12345601)"
              value={id}
              onChange={e => setId(e.target.value)}
            />
          </div>
          <button onClick={handleSearch} className="bg-slate-900 text-white px-10 rounded-2xl font-black">SEARCH</button>
        </div>

        {error && (
          <div className="mt-8 p-6 bg-rose-50 border-2 border-rose-100 rounded-2xl text-center">
            <Lock className="mx-auto text-rose-500 mb-2" size={32}/>
            <p className="text-rose-700 font-bold">{error}</p>
          </div>
        )}

        {patient && (
          <div className="mt-8 bg-emerald-50 p-8 rounded-[2rem] border-2 border-emerald-100 animate-in fade-in zoom-in">
            <div className="flex items-center gap-4 mb-6 text-emerald-700">
              <UserCheck /> <span className="font-black uppercase tracking-widest text-xs">Consent Verified</span>
            </div>
            <div className="grid grid-cols-2 gap-6">
              <div>
                <label className="text-[10px] font-black text-slate-400 uppercase">Full Name</label>
                <p className="text-xl font-bold">{patient.first_name} {patient.last_name}</p>
              </div>
              <div>
                <label className="text-[10px] font-black text-slate-400 uppercase">Registry ID</label>
                <p className="text-xl font-bold">{patient.patient_id}</p>
              </div>
              <div className="col-span-2 border-t pt-4 mt-2">
                <label className="text-[10px] font-black text-slate-400 uppercase">Phone</label>
                <p className="font-bold">{patient.phone}</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}