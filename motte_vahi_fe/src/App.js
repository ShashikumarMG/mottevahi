
import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { Gs } from './pages/Gs';
import { CreateUpdate } from './pages/CreateUpdate';
import { GovForm } from './pages/GovForm';
import { Home } from './pages/Home';
import { GovGs } from './pages/GovGs';

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Home/>} />
        <Route path="/apf" element={<CreateUpdate />} />
        <Route path="/government" element={<GovForm />} />
        <Route path="/govuc" element={<GovGs />} />
        <Route path="/apfuc" element={<Gs />} />
      </Routes>
    </Router>
  );
}

export default App;
