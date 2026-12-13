import { NavLink } from 'react-router-dom'

import { cn } from '@/lib/utils'

const links = [
  { to: '/', label: 'Dualidade' },
  { to: '/simulacao', label: 'Simulação' },
  { to: '/experimentos', label: 'Experimentos' },
  { to: '/casos', label: 'Casos' },
  { to: '/parecer', label: 'Parecer' },
]

export function Nav() {
  return (
    <header className="border-b border-border/80">
      <div className="mx-auto flex max-w-5xl flex-wrap items-center justify-between gap-4 px-6 py-5">
        <NavLink to="/" className="font-display text-lg tracking-tight">
          Zero / infinito
        </NavLink>
        <nav className="flex flex-wrap gap-1 text-sm text-muted">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              end={link.to === '/'}
              className={({ isActive }) =>
                cn('rounded-full px-3 py-1.5', isActive && 'bg-card text-foreground')
              }
            >
              {link.label}
            </NavLink>
          ))}
        </nav>
      </div>
    </header>
  )
}
