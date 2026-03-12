# ERP Clothing Factory

Production-ready starter repository for a clothing manufacturing ERP built with **FastAPI + React + Tailwind + PostgreSQL + Docker Compose**.

## Features and Modules

- Dashboard (KPIs + demand forecast)
- Materials, Suppliers, Purchases
- Products and Bill of Materials (technical sheet)
- Production orders and production simulation
- Inventory (raw and finished goods)
- Customers, Orders, Sales
- Reports and analytics (sales summary, demand forecast)
- Role-based authentication: Administrator / Manager / Operator

## Architecture

### Backend (Clean Architecture style)

```
backend/app/
  config/       # settings
  database/     # SQLAlchemy session/base
  models/       # DB entities
  schemas/      # Pydantic DTOs
  repositories/ # data-access logic
  services/     # business logic
  routers/      # API endpoints
  utils/        # security helpers
```

### Frontend

```
frontend/src/
  components/
  hooks/
  layouts/
  pages/
  services/
  styles/
```

## Database Model (key entities + relationships)

- `suppliers` 1:N `purchases`, 1:N `material_batches`
- `materials` 1:N `purchases`, 1:N `bill_of_materials`, 1:N `material_batches`
- `products` 1:N `bill_of_materials`, 1:N `production_orders`, 1:N `order_items`
- `production_orders` 1:N `production_steps`, `production_records`, `production_consumption`, `material_waste`, `production_costs`
- `inventory_products` references `products`, `colors`, `sizes`
- `customers` 1:N `orders`
- `orders` 1:N `order_items`, 1:1..N `sales`
- `users` stores auth users with role

Implemented tables:
`materials, suppliers, purchases, products, colors, sizes, bill_of_materials, production_orders, production_steps, production_records, inventory_products, customers, orders, order_items, sales, material_batches, production_consumption, material_waste, production_costs, users`

## Advanced Logic Included

- Automatic material consumption and cost simulation from BOM (`/simulation/production`)
- Automatic production suggestion when stock is below target (`/planning/suggestions`)
- Demand forecasting using historical order averages (`/analytics/forecast`)
- Sales KPI summary (`/analytics/sales-summary`)
- Profit estimation in production simulator

## Run with Docker

```bash
docker compose up --build
```

Services:
- Frontend: http://localhost:5173
- Backend API docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

## Local Development (without Docker)

### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export POSTGRES_HOST=localhost
python scripts/seed.py
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Overview

- `POST /api/v1/auth/login`
- `GET/POST /api/v1/materials`
- `GET/POST /api/v1/products`
- `GET/POST /api/v1/customers`
- `GET /api/v1/planning/suggestions`
- `GET /api/v1/analytics/forecast`
- `GET /api/v1/analytics/sales-summary`
- `POST /api/v1/simulation/production`

Use seeded admin credentials:
- `admin@factory.local` / `admin123`

## Simulated Development Commit Plan

1. **chore: initialize monorepo structure**  
   Added backend/frontend scaffolding, folder conventions, and base configuration.
2. **feat(backend): implement ERP domain entities and REST API**  
   Added SQLAlchemy models, repositories, services, routers, auth, and seed data.
3. **feat(frontend): add admin dashboard and module pages**  
   Added React app with sidebar/topbar layout, module routes, and API integration.
4. **feat(analytics): production simulation and forecasting**  
   Added simulation endpoint, planning suggestions, demand forecast, and sales KPIs.
5. **chore(devops): dockerize full stack**  
   Added backend/frontend Dockerfiles and docker-compose orchestration.

