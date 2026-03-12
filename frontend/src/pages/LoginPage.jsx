import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { useAuth } from '../hooks/useAuth'

export default function LoginPage() {
  const { login, loading } = useAuth()
  const navigate = useNavigate()
  const [email, setEmail] = useState('admin@factory.local')
  const [password, setPassword] = useState('admin123')
  const [error, setError] = useState('')

  const submit = async (e) => {
    e.preventDefault()
    const ok = await login(email, password)
    if (!ok) return setError('Invalid credentials')
    navigate('/')
  }

  return (
    <div className="min-h-screen flex items-center justify-center">
      <form onSubmit={submit} className="bg-white rounded-xl shadow p-6 w-96 space-y-3">
        <h1 className="text-xl font-bold">Factory ERP Login</h1>
        <input className="w-full border p-2 rounded" value={email} onChange={(e) => setEmail(e.target.value)} />
        <input type="password" className="w-full border p-2 rounded" value={password} onChange={(e) => setPassword(e.target.value)} />
        {error && <p className="text-red-600 text-sm">{error}</p>}
        <button className="w-full bg-slate-800 text-white py-2 rounded" disabled={loading}>Sign in</button>
      </form>
    </div>
  )
}
