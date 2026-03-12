import { useEffect, useState } from 'react'
import api from '../services/api'

export default function CustomersPage() {
  const [customers, setCustomers] = useState([])
  useEffect(() => { api.get('/customers').then((r) => setCustomers(r.data)).catch(() => {}) }, [])

  return (
    <section className="bg-white rounded-xl shadow p-4">
      <h2 className="font-semibold mb-3">Customers</h2>
      <table className="w-full text-left text-sm">
        <thead><tr><th>Name</th><th>Email</th><th>Phone</th></tr></thead>
        <tbody>{customers.map((c) => <tr key={c.id} className="border-t"><td>{c.name}</td><td>{c.email}</td><td>{c.phone}</td></tr>)}</tbody>
      </table>
    </section>
  )
}
