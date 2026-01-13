import React, { useState } from 'react';
import { Search, Lock, UserCheck, AlertCircle, FileText } from 'lucide-react';
import api from '../api';

export default function WorkerDashboard() {
  const [id, setId] = useState('');
  const [patient, setPatient] = useState(null);
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleSearch = async () => {
    if (!id) return;
    setError('');
    setPatient(null);
    setLoading(true);

    try {
      // Corrected path based on your main.py setup
      const res = await api.get(`/api/patients/search/${id}`);
      setPatient(res.data);
    } catch (err) {
      if (err.response?.status === 404) {
        setError("Patient record not found in registry.");
      } else if (err.response?.status === 403) {
        setError("Access Denied: You do not have active consent to view this record.");
      } else {
        setError("An error occurred while fetching the record.");
      }
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-8 max-w-4xl mx-auto space-y-6">
      <div className="flex items-center gap-3 mb-2">
        <div className="bg-blue-100 p-2 rounded-xl">
          <UserCheck className="text-blue-600" size={28} />
        </div>
        <h1 className="text-3xl font-bold text-slate-800">Clinical Registry</h1>
      </div>
      
      <div className="bg-white p-8 rounded-[2rem] shadow-xl border border-slate-100">
        <div className="flex gap-4">
          <div className="relative flex-1">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 text-slate-400" size={20} />
            <input 
              className="w-full pl-12 pr-4 py-4 bg-slate-50 border-2 border-transparent focus:border-blue-500 focus:bg-white transition-all outline-none rounded-2xl font-bold text-lg" 
              placeholder="Enter National ID (e.g. 12345601)"
              value={id}
              onChange={e => setId(e.target.value)}
              onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
            />
          </div>
          <button 
            onClick={handleSearch}
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 disabled:bg-slate-300 text-white px-8 py-4 rounded-2xl font-black transition-all shadow-lg shadow-blue-200"
          >
            {loading ? "SEARCHING..." : "FETCH RECORD"}
          </button>
        </div>

        {error && (
          <div className="mt-6 flex items-center gap-3 p-4 bg-rose-50 text-rose-600 rounded-2xl border border-rose-100 animate-in fade-in zoom-in duration-300">
            <AlertCircle size={20} />
            <p className="font-bold">{error}</p>
          </div>
        )}

        {patient && (
          <div className="mt-8 border-t border-slate-100 pt-8 animate-in slide-in-from-top-4 duration-500">
            <div className="flex justify-between items-start mb-6">
              <div>
                <h2 className="text-2xl font-black text-slate-800 uppercase tracking-tight">
                  {patient.first_name} {patient.last_name}
                </h2>
                <p className="text-slate-400 font-bold">ID: {patient.patient_id}</p>
              </div>
              <span className="px-4 py-1.5 bg-green-100 text-green-700 rounded-full text-xs font-black uppercase tracking-widest border border-green-200">
                Consent Active
              </span>
            </div>

            <div className="bg-slate-50 p-6 rounded-2xl border border-slate-100">
              <div className="flex items-center gap-2 mb-4 text-slate-400 uppercase text-xs font-black tracking-widest">
                <FileText size={14} />
                Clinical Notes
              </div>
              <p className="text-slate-700 leading-relaxed font-medium">
                {patient.clinical_records}
              </p>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}