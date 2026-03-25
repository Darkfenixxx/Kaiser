import { Suspense, lazy } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Navbar from './components/Navbar'

// ⚡ Bolt: Code splitting for routes to reduce initial bundle size.
// Only loads the JavaScript for the specific page being visited.
const Dashboard = lazy(() => import('./pages/Dashboard'))
const Alerts = lazy(() => import('./pages/Alerts'))
const Reports = lazy(() => import('./pages/Reports'))
const Zones = lazy(() => import('./pages/Zones'))

function App() {
  return (
    <BrowserRouter>
      <div className="app-layout">
        <Navbar />
        <main className="page-content">
          {/* ⚡ Bolt: Suspense boundary handles the loading state while the route chunk is fetched */}
          <Suspense fallback={<div style={{color:'var(--cyan)', fontFamily:'var(--font-mono)'}}>LOADING...</div>}>
            <Routes>
              <Route path="/" element={<Navigate to="/dashboard" />} />
              <Route path="/dashboard" element={<Dashboard />} />
              <Route path="/alerts" element={<Alerts />} />
              <Route path="/reports" element={<Reports />} />
              <Route path="/zones" element={<Zones />} />
            </Routes>
          </Suspense>
        </main>
      </div>
    </BrowserRouter>
  )
}

export default App