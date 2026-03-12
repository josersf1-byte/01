import { useEffect, useState } from 'react'
import api from '../services/api'

export default function MaterialsPage() {
  const [materials, setMaterials] = useState([])
  useEffect(() => { api.get('/materials').then((r) => setMaterials(r.data)).catch(() => {}) }, [])

  return (
    <section className="bg-white rounded-xl shadow p-4">
      <h2 className="font-semibold mb-3">Materials</h2>
      <table className="w-full text-left text-sm">
        <thead><tr><th>Name</th><th>Unit</th><th>Stock</th><th>Avg Cost</th></tr></thead>
        <tbody>{materials.map((m) => <tr key={m.id} className="border-t"><td>{m.name}</td><td>{m.unit}</td><td>{m.current_stock}</td><td>{m.avg_unit_cost}</td></tr>)}</tbody>
      </table>
    </section>
  )
}
