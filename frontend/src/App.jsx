import { useState, useEffect } from 'react'
import Login from './Login'
import './App.css'


function App() {
  const [token, setToken] = useState(() =>
    localStorage.getItem('accessToken')
  )

  const [productCount, setProductCount] = useState(0)
  const [selectedPage, setSelectedPage] = useState('Dashboard')
  const [products, setProducts] = useState([])
  const [warehouses, setWarehouses] = useState([])
  const [suppliers, setSuppliers] = useState([])
  const [stockLevels, setStockLevels] = useState([])
  const [lowStockProducts, setLowStockProducts] = useState([])
  const [showSupplierForm, setShowSupplierForm] = useState(false)
  const [editingSupplier, setEditingSupplier] = useState(null)
  const [showWarehouseForm, setShowWarehouseForm] = useState(false)
  const [editingWarehouse, setEditingWarehouse] = useState(null)
  const [showProductForm, setShowProductForm] = useState(false)
  const [editingProduct, setEditingProduct] = useState(null)
  useEffect(() => {
  const fetchProducts = async () => {
    try {
      const accessToken = localStorage.getItem('accessToken')

const response = await fetch(
  'http://127.0.0.1:8000/api/v1/products/',
  {
    method: 'GET',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${accessToken}`,
    },
  }
)

      if (!response.ok) {
        throw new Error('Could not fetch products')
      }

      const data = await response.json()

      setProductCount(data.count ?? data.results?.length ?? data.length ?? 0)
      setProducts(data.results ?? data)
    } catch (error) {
      console.error('Product API error:', error)
    }
  }

  if (token) {
    fetchProducts()
  }
}, [token])
useEffect(() => {
  const fetchWarehouses = async () => {
    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/v1/warehouses/',
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
          },
        }
      )

      if (!response.ok) {
        throw new Error('Could not fetch warehouses')
      }

      const data = await response.json()
      setWarehouses(data.results ?? data)

    } catch (error) {
      console.error('Warehouse API error:', error)
    }
  }

  if (token) {
    fetchWarehouses()
  }
}, [token])
useEffect(() => {
  const fetchSuppliers = async () => {
    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/v1/suppliers/',
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
          },
        }
      )

      if (!response.ok) {
        throw new Error('Could not fetch suppliers')
      }

      const data = await response.json()
      setSuppliers(data.results ?? data)

    } catch (error) {
      console.error('Supplier API error:', error)
    }
  }

  if (token) {
    fetchSuppliers()
  }
}, [token])
useEffect(() => {
  const fetchStockLevels = async () => {
    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/v1/stock/levels/',
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
          },
        }
      )

      if (!response.ok) {
        throw new Error('Could not fetch stock levels')
      }

      const data = await response.json()
      setStockLevels(data)

    } catch (error) {
      console.error('Stock Levels API error:', error)
    }
  }

  if (token) {
    fetchStockLevels()
  }
}, [token])
useEffect(() => {
  const fetchLowStock = async () => {
    try {
      const response = await fetch(
        'http://127.0.0.1:8000/api/v1/stock/low-stock/',
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
          },
        }
      )

      if (!response.ok) {
        throw new Error('Could not fetch low-stock products')
      }

      const data = await response.json()
      setLowStockProducts(data.low_stock_products)

    } catch (error) {
      console.error('Low Stock API error:', error)
    }
  }

  if (token) {
    fetchLowStock()
  }
}, [token])
    const handleAddProduct = async (event) => {
  event.preventDefault()

  const formData = new FormData(event.target)

  const productData = {
    name: formData.get('name'),
    sku: formData.get('sku'),
    category: formData.get('category'),
    unit: formData.get('unit'),
    selling_price: formData.get('selling_price'),
    cost_price: formData.get('cost_price'),
    low_stock_threshold: formData.get('low_stock_threshold'),
  }

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/api/v1/products/',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(productData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setProducts((current) => [...current, data])
    setProductCount((count) => count + 1)
    setShowProductForm(false)

    alert('Product added successfully!')
  } catch (error) {
    alert('Could not add product. Please try again.')
    console.error(error)
  }
}
    const handleDeleteProduct = async (productId) => {
  const confirmDelete = window.confirm(
    'Are you sure you want to delete this product?'
  )

  if (!confirmDelete) return

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/products/${productId}/`,
      {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
      }
    )

    if (!response.ok) {
      throw new Error('Could not delete product')
    }

    setProducts((current) =>
      current.filter((product) => product.id !== productId)
    )

    setProductCount((count) => Math.max(0, count - 1))

    alert('Product deleted successfully!')
  } catch (error) {
    console.error(error)
    alert('Delete failed. Please check your login and try again.')
  }
}
const handleUpdateProduct = async (event) => {
  event.preventDefault()

  const formData = new FormData(event.target)
  const productId = editingProduct.id

  const productData = {
    name: formData.get('name'),
    sku: formData.get('sku'),
    category: formData.get('category'),
    unit: formData.get('unit'),
    selling_price: formData.get('selling_price'),
    cost_price: formData.get('cost_price'),
    low_stock_threshold: formData.get('low_stock_threshold'),
  }

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/products/${productId}/`,
      {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(productData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setProducts((current) =>
      current.map((product) =>
        product.id === productId ? data : product
      )
    )

    setEditingProduct(null)
    alert('Product updated successfully!')
  } catch (error) {
    console.error(error)
    alert('Could not update product.')
  }
}
 const handleAddWarehouse = async (event) => {  
  event.preventDefault()

  const formData = new FormData(event.target)

  const warehouseData = {
    name: formData.get('name'),
    code: formData.get('code'),
    address: formData.get('address'),
  }

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/api/v1/warehouses/',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(warehouseData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setWarehouses((current) => [...current, data])
    setShowWarehouseForm(false)
    alert('Warehouse added successfully!')

  } catch (error) {
    console.error(error)
    alert('Could not add warehouse.')
  }
}

const handleEditWarehouse = (warehouse) => {
  setEditingWarehouse(warehouse)
  setShowWarehouseForm(true)
}

const handleUpdateWarehouse = async (event) => {
  event.preventDefault()

  const formData = new FormData(event.target)

  const warehouseData = {
    name: formData.get('name'),
    code: formData.get('code'),
    address: formData.get('address'),
  }

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/warehouses/${editingWarehouse.id}/`,
      {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(warehouseData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setWarehouses((current) =>
      current.map((warehouse) =>
        warehouse.id === data.id ? data : warehouse
      )
    )

    setEditingWarehouse(null)
    setShowWarehouseForm(false)
    alert('Warehouse updated successfully!')

  } catch (error) {
    console.error(error)
    alert('Could not update warehouse.')
  }
}

const handleDeleteWarehouse = async (warehouseId) => {
  const confirmDelete = window.confirm(
    'Are you sure you want to delete this warehouse?'
  )

  if (!confirmDelete) return

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/warehouses/${warehouseId}/`,
      {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
      }
    )

    if (!response.ok) {
      const data = await response.json()
      alert(JSON.stringify(data))
      return
    }

    setWarehouses((current) =>
      current.filter((warehouse) => warehouse.id !== warehouseId)
    )

    alert('Warehouse deleted successfully!')

  } catch (error) {
    console.error(error)
    alert('Could not delete warehouse.')
  }
}


const handleAddSupplier = async (event) => {
  event.preventDefault()

  const formData = new FormData(event.target)

  const supplierData = {
    name: formData.get('name'),
    email: formData.get('email'),
    phone: formData.get('phone'),
    contact_person: formData.get('contact_person'),
    address: formData.get('address'),
  }

  try {
    const response = await fetch(
      'http://127.0.0.1:8000/api/v1/suppliers/',
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(supplierData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setSuppliers((current) => [...current, data])
    setShowSupplierForm(false)

    alert('Supplier added successfully!')
  } catch (error) {
    console.error(error)
    alert('Could not add supplier.')
  }
} 
const handleUpdateSupplier = async (event) => {
  event.preventDefault()

  const formData = new FormData(event.target)

  const supplierData = {
    name: formData.get('name'),
    email: formData.get('email'),
    phone: formData.get('phone'),
    contact_person: formData.get('contact_person'),
    address: formData.get('address'),
  }

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/suppliers/${editingSupplier.id}/`,
      {
        method: 'PATCH',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
        body: JSON.stringify(supplierData),
      }
    )

    const data = await response.json()

    if (!response.ok) {
      alert(JSON.stringify(data))
      return
    }

    setSuppliers((current) =>
      current.map((supplier) =>
        supplier.id === data.id ? data : supplier
      )
    )

    setEditingSupplier(null)
    alert('Supplier updated successfully!')
  } catch (error) {
    console.error(error)
    alert('Could not update supplier.')
  }
}
const handleDeleteSupplier = async (supplierId) => {
  const confirmDelete = window.confirm(
    'Are you sure you want to delete this supplier?'
  )

  if (!confirmDelete) return

  try {
    const response = await fetch(
      `http://127.0.0.1:8000/api/v1/suppliers/${supplierId}/`,
      {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer ${localStorage.getItem('accessToken')}`,
        },
      }
    )

    if (!response.ok) {
      const data = await response.json()
      alert(JSON.stringify(data))
      return
    }

    setSuppliers((current) =>
      current.filter((supplier) => supplier.id !== supplierId)
    )

    alert('Supplier deleted successfully!')
  } catch (error) {
    console.error(error)
    alert('Could not delete supplier.')
  }
} 
const handleLogout = () => {
  localStorage.removeItem('accessToken')
  localStorage.removeItem('refreshToken')
  setToken(null)
}

  if (!token) {
    return <Login onLogin={setToken} />
  }

  return (
    <div className="app-container">

      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">StockFlow</h2>
        <p className="company-name">GREEN MART</p>

        <nav>
  <a
    href="#dashboard"
    className={selectedPage === 'Dashboard' ? 'active' : ''}
    onClick={() => setSelectedPage('Dashboard')}
  >
    ▦ Dashboard
  </a>

  <a
    href="#products"
    className={selectedPage === 'Products' ? 'active' : ''}
    onClick={() => setSelectedPage('Products')}
  >
    ▣ Products
  </a>

  <a
  href="#warehouses"
  className={selectedPage === 'Warehouses' ? 'active' : ''}
  onClick={() => setSelectedPage('Warehouses')}
>
  ▤ Warehouses
</a>
  <a
  href="#"
  className={selectedPage === 'Suppliers' ? 'active' : ''}
  onClick={() => setSelectedPage('Suppliers')}
>
  Suppliers
</a>
  <a
  href="#"
  className={selectedPage === 'Inventory' ? 'active' : ''}
  onClick={() => setSelectedPage('Inventory')}
>
  Inventory
</a>
  <a href="#low-stock" onClick={() => setSelectedPage('Low Stock')}>⚠ Low Stock</a>
    <a href="#reports">▥ Reports</a>
</nav>

        <div className="sidebar-bottom">
          <p>Inventory Management</p>
          <small>Version 1.0.0</small>
        </div>
      </aside>

      {/* Main Content */}
      <main className="main-content">

        <header className="topbar">
          <div>
            <h2>{selectedPage}</h2>
            <p>Welcome back! Here's your inventory overview.</p>
          </div>

          <div className="user-profile">
            <div className="avatar">A</div>
      <div>
          <strong>Admin User</strong>
          <small>Administrator</small>
      </div>
          <button onClick={handleLogout}>Logout</button>
      </div>
        </header>

        {selectedPage === 'Products' ? (
  <section className="panel">
    <div className="panel-heading">
      <h3>Product List</h3>
      <button onClick={() => setShowProductForm(!showProductForm)}>
        + Add Product
      </button>
      <span>{products.length} products</span>
    </div>
          {(showProductForm || editingProduct) && (
  <form
    onSubmit={editingProduct ? handleUpdateProduct : handleAddProduct}
    className="product-form"
  >

    <h3>{editingProduct ? 'Edit Product' : 'Add New Product'}</h3>

    <input
      name="name"
      placeholder="Product Name"
      defaultValue={editingProduct?.name || ''}
      required
    />

    <input
      name="sku"
      placeholder="SKU"
      defaultValue={editingProduct?.sku || ''}
      required
    />

    <input
      name="category"
      placeholder="Category"
      defaultValue={editingProduct?.category || ''}
    />

    <input
      name="unit"
      placeholder="Unit (e.g. piece)"
      defaultValue={editingProduct?.unit || ''}
      required
    />

    <input
      name="selling_price"
      type="number"
      step="0.01"
      placeholder="Selling Price"
      defaultValue={editingProduct?.selling_price || ''}
      required
    />

    <input
      name="cost_price"
      type="number"
      step="0.01"
      placeholder="Cost Price"
      defaultValue={editingProduct?.cost_price || ''}
      required
    />

    <input
      name="low_stock_threshold"
      type="number"
      placeholder="Low Stock Threshold"
      defaultValue={editingProduct?.low_stock_threshold ?? 0}
      required
    />

    <button type="submit">
      {editingProduct ? 'Update Product' : 'Save Product'}
    </button>

    <button
      type="button"
      onClick={() => {
        setShowProductForm(false)
        setEditingProduct(null)
      }}
    >
      Cancel
    </button>

  </form>
)}
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Product Name</th>
          <th>SKU</th>
          <th>Category</th>
          <th>Selling Price</th>
          <th>Cost Price</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        {products.map((product) => (
          <tr key={product.id}>
            <td>{product.id}</td>
            <td>{product.name}</td>
            <td>{product.sku}</td>
            <td>{product.category || '-'}</td>
            <td>₹{product.selling_price}</td>
            <td>₹{product.cost_price}</td>
            <td>
              <button onClick={() => setEditingProduct(product)}>
                Edit
              </button>
          <button onClick={() => handleDeleteProduct(product.id)}>
            Delete
          </button>
            </td>
          </tr>
        ))}
      </tbody>
    </table>

    {products.length === 0 && (
      <p>No products found.</p>
    )}
  </section>
) : selectedPage === 'Warehouses' ? (
  <section className="panel">
    <div className="panel-heading">
      <h3>Warehouse List</h3>
      <button onClick={() => setShowWarehouseForm(!showWarehouseForm)}>
        + Add Warehouse
      </button>
      <span>{warehouses.length} warehouses</span>
    </div>
      
  
{showWarehouseForm && (
  <form
    onSubmit={editingWarehouse ? handleUpdateWarehouse : handleAddWarehouse}
    className="product-form"
  >
    <h3>{editingWarehouse ? 'Edit Warehouse' : 'Add New Warehouse'}</h3>

    <input
      name="name"
      placeholder="Warehouse Name"
      defaultValue={editingWarehouse?.name || ''}
      required
    />

    <input
      name="code"
      placeholder="Warehouse Code"
      defaultValue={editingWarehouse?.code || ''}
      required
    />

    <input
      name="address"
      placeholder="Warehouse Address"
      defaultValue={editingWarehouse?.address || ''}
    />

    <button type="submit">
      {editingWarehouse ? 'Update Warehouse' : 'Save Warehouse'}
    </button>

    <button
      type="button"
      onClick={() => {
        setShowWarehouseForm(false)
        setEditingWarehouse(null)
      }}
    >
      Cancel
    </button>
  </form>
)}

    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Warehouse Name</th>
          <th>Code</th>
          <th>Address</th>
          <th>Actions</th>

        </tr>
      </thead>

  <tbody>
    {warehouses.map((warehouse) => (
      <tr key={warehouse.id}>
        <td>{warehouse.id}</td>
        <td>{warehouse.name}</td>
        <td>{warehouse.code}</td>
        <td>{warehouse.address || '-'}</td>
        <td>
          <button onClick={() => handleEditWarehouse(warehouse)}>
            Edit
          </button>

          <button onClick={() => handleDeleteWarehouse(warehouse.id)}>
            Delete
          </button>
        </td>
      </tr>
    ))}
</tbody>
</table>

  {warehouses.length === 0 && (
    <p>No warehouses found.</p>
  )}
</section>


) : selectedPage === 'Inventory' ? (
  <section className="panel">
    <div className="panel-heading">
      <h3>Inventory / Stock Levels</h3>
      <span>{stockLevels.length} stock records</span>
    </div>

    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Product</th>
          <th>SKU</th>
          <th>Warehouse</th>
          <th>Quantity Available</th>
        </tr>
      </thead>

      <tbody>
        {stockLevels.map((stock) => (
          <tr key={stock.id}>
            <td>{stock.id}</td>
            <td>{stock.product_name}</td>
            <td>{stock.sku}</td>
            <td>{stock.warehouse_name}</td>
            <td>{stock.quantity_on_hand}</td>
          </tr>
        ))}
      </tbody>
    </table>

    {stockLevels.length === 0 && (
      <p>No stock records found.</p>
    )}
  </section>
) : selectedPage === 'Low Stock' ? (
  <section className="panel">
    <div className="panel-heading">
      <h3>Low Stock Alerts</h3>
      <span>{lowStockProducts.length} items need attention</span>
    </div>

    <table>
      <thead>
        <tr>
          <th>Product</th>
          <th>SKU</th>
          <th>Warehouse</th>
          <th>Available Quantity</th>
        </tr>
      </thead>

      <tbody>
        {lowStockProducts.map((item) => (
          <tr key={item.id}>
            <td>{item.product_name}</td>
            <td>{item.sku}</td>
            <td>{item.warehouse_name}</td>
            <td>{item.quantity_on_hand}</td>
          </tr>
        ))}
      </tbody>
    </table>

    {lowStockProducts.length === 0 && (
      <p>No low-stock items found.</p>
    )}
  </section>
) : selectedPage === 'Suppliers' ? (
  <section className="panel">
    <div className="panel-heading">
  <h3>Supplier List</h3>

  <button onClick={() => setShowSupplierForm(!showSupplierForm)}>
    + Add Supplier
  </button>

  <span>{suppliers.length} suppliers</span>
</div>
{(showSupplierForm || editingSupplier) && (
  <form
    onSubmit={editingSupplier ? handleUpdateSupplier : handleAddSupplier}
    className="product-form"
  >
    <h3>Add New Supplier</h3>

    <input
      name="name"
      placeholder="Supplier Name"
      defaultValue={editingSupplier?.name || ''}
      required
    />

    <input
      name="email"
      type="email"
      placeholder="Email"
      defaultValue={editingSupplier?.email || ''}
    />

    <input
      name="phone"
      placeholder="Phone Number"
      defaultValue={editingSupplier?.phone || ''}
    />

     <input
      name="contact_person"
      placeholder="Contact Person"
      defaultValue={editingSupplier?.contact_person || ''}
    />

    <input
      name="address"
      placeholder="Address"
      defaultValue={editingSupplier?.address || ''}
    />

    <button type="submit">
  {editingSupplier ? 'Update Supplier' : 'Save Supplier'}
</button>

<button
  type="button"
  onClick={() => {
    setShowSupplierForm(false)
    setEditingSupplier(null)
  }}
>
  Cancel
</button>
  </form>
)}
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Supplier Name</th>
          <th>Email</th>
          <th>Phone</th>
          <th>Contact Person</th>
          <th>Actions</th>
        </tr>
      </thead>

      <tbody>
        {suppliers.map((supplier) => (
  <tr key={supplier.id}>
    <td>{supplier.id}</td>
    <td>{supplier.name}</td>
    <td>{supplier.email || '-'}</td>
    <td>{supplier.phone || '-'}</td>
    <td>{supplier.contact_person || '-'}</td>
    
    <td>
  <button onClick={() => setEditingSupplier(supplier)}>
    Edit
  </button>

  <button onClick={() => handleDeleteSupplier(supplier.id)}>
    Delete
  </button>
</td>
  </tr>
))}
      </tbody>
    </table>

    {suppliers.length === 0 && (
      <p>No suppliers found.</p>
    )}
  </section>
) : (
  <>
    {/* Summary Cards */}
    <section className="stats-grid">

          <div className="stat-card">
            <div className="stat-icon purple">▣</div>
            <p>Total Products</p>
            <h2>{productCount}</h2>
            <small>Products registered</small>
          </div>

          <div className="stat-card">
            <div className="stat-icon blue">▤</div>
            <p>Total Warehouses</p>
            <h2>4</h2>
            <small>Active locations</small>
          </div>

          <div className="stat-card">
            <div className="stat-icon green">⇅</div>
            <p>Total Stock Units</p>
            <h2>2,450</h2>
            <small>Units available</small>
          </div>

          <div className="stat-card">
            <div className="stat-icon orange">!</div>
            <p>Low Stock Items</p>
            <h2>{lowStockProducts.length}</h2>
            <small>Needs attention</small>
          </div>

        </section>

        {/* Main Dashboard Sections */}
        <section className="content-grid">

          <div className="panel">
            <div className="panel-heading">
              <h3>Inventory Overview</h3>
              <span>Current stock</span>
            </div>

            <div className="overview-number">2,450 Units</div>
            <p className="muted">Stock across all warehouses</p>

            <div className="stock-bar">
              <div className="stock-filled"></div>
            </div>

            <div className="stock-legend">
              <span>● Available stock</span>
              <span>● Low stock</span>
            </div>
          </div>

          <div className="panel">
            <div className="panel-heading">
              <h3>Quick Actions</h3>
            </div>

            <div className="quick-actions">
              <button>+ Add Product</button>
              <button>+ Add Warehouse</button>
              <button>⇄ Transfer Stock</button>
              <button>↓ Record Purchase</button>
            </div>
          </div>

        </section>

        {/* Recent Transactions */}
        <section className="panel transactions">
          <div className="panel-heading">
            <h3>Recent Transactions</h3>
            <a href="#inventory">View all</a>
          </div>

          <table>
            <thead>
              <tr>
                <th>Product</th>
                <th>Type</th>
                <th>Warehouse</th>
                <th>Quantity</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              <tr>
                <td>Laptop</td>
                <td>Purchase</td>
                <td>Main Warehouse</td>
                <td>+10</td>
                <td><span className="status success">Completed</span></td>
              </tr>

              <tr>
                <td>Keyboard</td>
                <td>Sale</td>
                <td>Main Warehouse</td>
                <td>-5</td>
                <td><span className="status success">Completed</span></td>
              </tr>

              <tr>
                <td>Mouse</td>
                <td>Transfer</td>
                <td>Branch Warehouse</td>
                <td>+4</td>
                <td><span className="status success">Completed</span></td>
              </tr>
            </tbody>
          </table>
        </section>

        </>
)}

<footer>
  © 2026 StockFlow Inventory Management System
</footer>


        </main>
    </div>
  )
}

export default App

