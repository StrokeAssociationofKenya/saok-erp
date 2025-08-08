import React from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom'
import Home from './pages/Home'
import Patients from './pages/Patients'
import Programs from './pages/Programs'

function App(){
  return (
    <BrowserRouter>
      <nav style={{padding:20, borderBottom:'1px solid #ccc'}}>
        <Link to="/" style={{marginRight:10}}>Home</Link>
        <Link to="/patients" style={{marginRight:10}}>Patients</Link>
        <Link to="/programs">Programs</Link>
      </nav>
      <Routes>
        <Route path="/" element={<Home/>}/>
        <Route path="/patients" element={<Patients/>}/>
        <Route path="/programs" element={<Programs/>}/>
      </Routes>
    </BrowserRouter>
  )
}

createRoot(document.getElementById('root')!).render(<App />)
