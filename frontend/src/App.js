import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import Dashboard from './pages/Dashboard';
import Transactions from './pages/Transactions';
import AIInsights from './pages/AIInsights';
import Login from './pages/Login';
import Signup from './pages/Signup';

const PrivateRoute = ({ children }) => {
  const token = localStorage.getItem('access_token');
  return token ? (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      {children}
    </div>
  ) : <Navigate to="/login" />;
};

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/login" element={<Login />} />
        <Route path="/signup" element={<Signup />} />
        
        <Route path="/" element={
          <PrivateRoute>
            <Dashboard />
          </PrivateRoute>
        } />
        
        <Route path="/transactions" element={
          <PrivateRoute>
            <Transactions />
          </PrivateRoute>
        } />
        
        <Route path="/ai-insights" element={
          <PrivateRoute>
            <AIInsights />
          </PrivateRoute>
        } />
      </Routes>
    </Router>
  );
}

export default App;
