import { useEffect, useState } from 'react'
import { Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import api from '../services/api'

export default function DashboardPage() {
  const [summary, setSummary] = useState({ total_sales: 0, avg_ticket: 0 })
  const [forecast, setForecast] = useState([])

  useEffect(() => {
    api.get('/analytics/sales-summary').then((r) => setSummary(r.data)).catch(() => {})
    api.get('/analytics/forecast').then((r) => setForecast(r.data)).catch(() => {})
  }, [])

  return (
    <div className="space-y-6">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <Card title="Total Sales" value={`$${summary.total_sales.toFixed(2)}`} />
        <Card title="Average Ticket" value={`$${summary.avg_ticket.toFixed(2)}`} />
        <Card title="Forecast Items" value={forecast.length} />
      </div>
      <section className="bg-white rounded-xl shadow p-4 h-80">
        <h2 className="font-semibold mb-3">Demand Forecast</h2>
        <ResponsiveContainer width="100%" height="90%">
          <BarChart data={forecast}>
            <XAxis dataKey="product_name" />
            <YAxis />
            <Tooltip />
            <Bar dataKey="next_month_forecast" fill="#334155" />
          </BarChart>
        </ResponsiveContainer>
      </section>
    </div>
  )
}

function Card({ title, value }) {
  return (
    <div className="bg-white rounded-xl shadow p-4">
      <p className="text-slate-500 text-sm">{title}</p>
      <p className="text-2xl font-bold">{value}</p>
    </div>
  )
}
