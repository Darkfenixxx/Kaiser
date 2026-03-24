import { NavLink } from 'react-router-dom'
import './Navbar.css'

export default function Navbar() {
  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <div className="logo-placeholder">
          <span className="logo-icon">K</span>
        </div>
        <span className="brand-name">KAISER</span>
      </div>

      <div className="navbar-links">
        <NavLink to="/dashboard" className={({isActive}) => isActive ? 'nav-link active' : 'nav-link'}>
          DASHBOARD
        </NavLink>
        <NavLink to="/alerts" className={({isActive}) => isActive ? 'nav-link active' : 'nav-link'}>
          ALERTS
        </NavLink>
        <NavLink to="/reports" className={({isActive}) => isActive ? 'nav-link active' : 'nav-link'}>
          REPORTS
        </NavLink>
        <NavLink to="/zones" className={({isActive}) => isActive ? 'nav-link active' : 'nav-link'}>
          ZONES
        </NavLink>
      </div>

      <div className="navbar-right">
        <div className="status-dot"></div>
        <span className="status-text mono">SENTINEL NODE 042</span>
      </div>
    </nav>
  )
}