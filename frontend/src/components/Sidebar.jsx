import { NavLink } from 'react-router-dom'

const links = [
  ['/', 'Dashboard'],
  ['/materials', 'Materials'],
  ['/suppliers', 'Suppliers'],
  ['/products', 'Products'],
  ['/production', 'Production'],
  ['/inventory', 'Inventory'],
  ['/customers', 'Customers'],
  ['/orders', 'Orders'],
  ['/reports', 'Reports']
]

export default function Sidebar() {
  return (
    <aside className="w-64 bg-slate-900 text-white min-h-screen p-4">
      <h1 className="font-bold text-xl mb-8">Factory ERP</h1>
      <nav className="space-y-2">
        {links.map(([to, label]) => (
          <NavLink key={to} to={to} className="block px-3 py-2 rounded hover:bg-slate-700">
            {label}
          </NavLink>
        ))}
      </nav>
    </aside>
  )
}
