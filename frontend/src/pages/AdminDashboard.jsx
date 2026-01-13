import React, { useState, useEffect } from 'react';
import { ShieldAlert, RefreshCcw, Search } from 'lucide-react';
import api from '../api';

export default function AdminDashboard() {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);

  const fetchLogs = async () => {
    setLoading(true);
    try {
      const res = await api.get('/admin/logs');
      setLogs(res.data);
    } catch (err) {
      console.error("Failed to fetch logs", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchLogs();
  }, []);

  return (
    <div className="p-8 max-w-6xl mx-auto space-y-6">
      <header className="flex justify-between items-center">
        <div className="flex items-center gap-3">
          <div className="bg-amber-100 p-2 rounded-xl">
            <ShieldAlert className="text-amber-600" size={28} />
          </div>
          <h1 className="text-3xl font-bold text-slate-800">System Audit Trail</h1>
        </div>
        <button 
          onClick={fetchLogs}
          className="flex items-center gap-2 text-sm font-bold text-blue-600 hover:bg-blue-50 px-4 py-2 rounded-lg transition-colors"
        >
          <RefreshCcw size={16} /> Refresh Logs
        </button>
      </header>

      <div className="bg-white rounded-[2rem] shadow-sm border border-slate-200 overflow-hidden">
        <table className="w-full text-left">
          <thead>
            <tr className="bg-slate-50 border-b border-slate-200">
              <th className="p-6 text-xs font-black text-slate-500 uppercase tracking-widest">User ID</th>
              <th className="p-6 text-xs font-black text-slate-500 uppercase tracking-widest">Action</th>
              <th className="p-6 text-xs font-black text-slate-500 uppercase tracking-widest">Resource</th>
              <th className="p-6 text-xs font-black text-slate-500 uppercase tracking-widest">Timestamp</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-100">
            {loading ? (
              <tr><td colSpan="4" className="p-20 text-center text-slate-400 font-medium">Loading compliance records...</td></tr>
            ) : logs.length === 0 ? (
              <tr><td colSpan="4" className="p-20 text-center text-slate-400 font-medium">No audit logs found.</td></tr>
            ) : (
              logs.map((log) => (
                <tr key={log.id} className="hover:bg-slate-50/50 transition-colors">
                  <td className="p-6 font-bold text-slate-700">User #{log.user_id}</td>
                  <td className="p-6">
                    <span className="px-3 py-1 bg-blue-50 text-blue-700 rounded-full text-[10px] font-black uppercase border border-blue-100">
                      {log.action}
                    </span>
                  </td>
                  <td className="p-6 text-slate-600 font-medium">{log.resource_accessed}</td>
                  <td className="p-6 text-slate-400 text-sm">{new Date(log.timestamp).toLocaleString()}</td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}