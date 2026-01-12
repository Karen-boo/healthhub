import React, { useState } from 'react';

// --- Mock Components (Replace these with your actual files later) ---
const Sidebar = ({ role }) => (
  <div className="w-64 bg-slate-800 p-5">
    <h2 className="text-xl font-bold mb-5">HealthHub</h2>
    <p className="text-sm text-slate-400">Role: {role}</p>
  </div>
);

const PatientView = ({ user }) => <div><h1 className="text-2xl">My Medical Records</h1><p>Welcome, {user.email}</p></div>;
const DoctorView = ({ user }) => <div><h1 className="text-2xl">Patient Clinical Search</h1><p>Search by National ID...</p></div>;
const AdminView = ({ user }) => <div><h1 className="text-2xl">System Administration</h1><p>Manage Logs & Users</p></div>;
const NotificationSystem = () => <div className="fixed bottom-5 right-5 bg-blue-600 p-3 rounded">No new requests</div>;

// --- Login Component ---
const Login = ({ onLogin }) => {
  const [email, setEmail] = useState('');
  const [pass, setPass] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    // Simple logic to match your backend seeder roles
    let role = 'patient';
    if (email.includes('doctor')) role = 'doctor';
    if (email.includes('admin')) role = 'admin';
    onLogin({ email, role });
  };

  return (
    <div className="flex items-center justify-center h-screen bg-slate-900">
      <form onSubmit={handleSubmit} className="bg-slate-800 p-8 rounded shadow-lg">
        <h2 className="text-white text-2xl mb-5">HealthHub Login</h2>
        <input 
          className="block w-full mb-3 p-2 rounded bg-slate-700 text-white" 
          placeholder="Email" 
          onChange={(e) => setEmail(e.target.value)}
        />
        <input 
          type="password"
          className="block w-full mb-5 p-2 rounded bg-slate-700 text-white" 
          placeholder="Password" 
          onChange={(e) => setPass(e.target.value)}
        />
        <button className="w-full bg-blue-600 text-white py-2 rounded">Login</button>
      </form>
    </div>
  );
};

// --- Main App Component ---
const App = () => {
  const [user, setUser] = useState(null);

  if (!user) {
    return <Login onLogin={setUser} />;
  }

  return (
    <div className="flex h-screen bg-slate-900 text-white">
      <Sidebar role={user.role} />
      <main className="flex-1 p-10">
        {user.role === 'patient' && <PatientView user={user} />}
        {user.role === 'doctor' && <DoctorView user={user} />}
        {user.role === 'admin' && <AdminView user={user} />}
      </main>
      <NotificationSystem />
    </div>
  );
};

// CRITICAL: This is the line that fixes your "Uncaught SyntaxError"
export default App;
