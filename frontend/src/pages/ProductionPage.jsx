import { useState } from 'react'
import api from '../services/api'

export default function ProductionPage() {
  const [result, setResult] = useState(null)

  const runSimulation = async () => {
    const { data } = await api.post('/simulation/production', { product_id: 1, quantity: 100 })
    setResult(data)
  }

  return (
    <div className="space-y-4">
      <button onClick={runSimulation} className="bg-slate-800 text-white px-4 py-2 rounded">Run Production Simulator</button>
      {result && <pre className="bg-white p-4 rounded-xl shadow text-xs overflow-auto">{JSON.stringify(result, null, 2)}</pre>}
    </div>
  )
}
