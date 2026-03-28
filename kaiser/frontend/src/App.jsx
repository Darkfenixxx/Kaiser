import { Suspense, lazy } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Navbar from './components/Navbar'

// ⚡ Bolt: Implemented route-based code splitting
// Why: Reduces initial bundle size by loading page components only when their route is accessed
// Impact: Smaller initial JavaScript payload, leading to faster First Contentful Paint (FCP)
const Dashboard = lazy(() => import('./pages/Dashboard'))
const Alerts = lazy(() => import('./pages/Alerts'))
const Reports = lazy(() => import('./pages/Reports'))
const Zones = lazy(() => import('./pages/Zones'))

// Fallback component for Suspense
const PageLoader = () => (
  <div style={{ color: 'var(--cyan)', fontFamily: 'var(--font-mono)', padding: '20px' }}>
    LOADING SYSTEM MODULES...
  </div>
)

function App() {
  return (
    <BrowserRouter>
      <div className="app-layout">
        <Navbar />
        <main className="page-content">
          <Suspense fallback={<PageLoader />}>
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