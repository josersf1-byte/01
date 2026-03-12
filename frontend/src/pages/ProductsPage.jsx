import { useEffect, useState } from 'react'
import api from '../services/api'

export default function ProductsPage() {
  const [products, setProducts] = useState([])
  useEffect(() => { api.get('/products').then((r) => setProducts(r.data)).catch(() => {}) }, [])

  return (
    <section className="bg-white rounded-xl shadow p-4">
      <h2 className="font-semibold mb-3">Products</h2>
      <table className="w-full text-left text-sm">
        <thead><tr><th>SKU</th><th>Name</th><th>Category</th><th>Base Price</th></tr></thead>
        <tbody>{products.map((p) => <tr key={p.id} className="border-t"><td>{p.sku}</td><td>{p.name}</td><td>{p.category}</td><td>{p.base_price}</td></tr>)}</tbody>
      </table>
    </section>
  )
}
