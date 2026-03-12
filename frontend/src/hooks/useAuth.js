import { useState } from 'react'
import api from '../services/api'

export function useAuth() {
  const [loading, setLoading] = useState(false)

  const login = async (email, password) => {
    setLoading(true)
    try {
      const { data } = await api.post('/auth/login', { email, password })
      localStorage.setItem('token', data.access_token)
      return true
    } catch {
      return false
    } finally {
      setLoading(false)
    }
  }

  const logout = () => localStorage.removeItem('token')

  return { loading, login, logout, isAuthenticated: Boolean(localStorage.getItem('token')) }
}
