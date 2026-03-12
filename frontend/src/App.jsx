import { Navigate, Route, Routes } from 'react-router-dom'
import AdminLayout from './layouts/AdminLayout'
import { useAuth } from './hooks/useAuth'
import CustomersPage from './pages/CustomersPage'
import DashboardPage from './pages/DashboardPage'
import InventoryPage from './pages/InventoryPage'
import LoginPage from './pages/LoginPage'
import MaterialsPage from './pages/MaterialsPage'
import OrdersPage from './pages/OrdersPage'
import ProductsPage from './pages/ProductsPage'
import ProductionPage from './pages/ProductionPage'
import ReportsPage from './pages/ReportsPage'
import SuppliersPage from './pages/SuppliersPage'

function ProtectedRoute({ children }) {
  const { isAuthenticated } = useAuth()
  return isAuthenticated ? children : <Navigate to="/login" replace />
}

function AppShell({ page }) {
  return <AdminLayout>{page}</AdminLayout>
}

export default function App() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/" element={<ProtectedRoute><AppShell page={<DashboardPage />} /></ProtectedRoute>} />
      <Route path="/materials" element={<ProtectedRoute><AppShell page={<MaterialsPage />} /></ProtectedRoute>} />
      <Route path="/suppliers" element={<ProtectedRoute><AppShell page={<SuppliersPage />} /></ProtectedRoute>} />
      <Route path="/products" element={<ProtectedRoute><AppShell page={<ProductsPage />} /></ProtectedRoute>} />
      <Route path="/production" element={<ProtectedRoute><AppShell page={<ProductionPage />} /></ProtectedRoute>} />
      <Route path="/inventory" element={<ProtectedRoute><AppShell page={<InventoryPage />} /></ProtectedRoute>} />
      <Route path="/customers" element={<ProtectedRoute><AppShell page={<CustomersPage />} /></ProtectedRoute>} />
      <Route path="/orders" element={<ProtectedRoute><AppShell page={<OrdersPage />} /></ProtectedRoute>} />
      <Route path="/reports" element={<ProtectedRoute><AppShell page={<ReportsPage />} /></ProtectedRoute>} />
    </Routes>
  )
}
