# Energy Management System

A full-stack web application for managing customers and meter readings, built with React, FastAPI, and PostgreSQL, all running in Docker containers.

## Architecture

- **Frontend**: React 18 with Tailwind CSS and Material Design principles
- **Backend**: FastAPI with SQLAlchemy ORM
- **Database**: PostgreSQL 15
- **Containerization**: Docker and Docker Compose

## Prerequisites

- Docker Desktop (or Docker Engine + Docker Compose)
- Git

## Quick Start

1. Clone the repository (if applicable)

2. Start all services:
   ```bash
   docker-compose up --build
   ```

3. Access the application:
   - **Frontend**: http://localhost:3000
   - **Backend API**: http://localhost:8000
   - **Swagger UI**: http://localhost:8000/docs
   - **ReDoc**: http://localhost:8000/redoc

## Project Structure

```
.
├── backend/          # FastAPI backend
├── frontend/         # React frontend
├── docker-compose.yml
├── PLAN.md          # Detailed project plan
└── README.md
```

## Features

### Customer Management
- Create, read, update, and delete customers
- Search and sort customer data
- Form validation (frontend and backend)
- Responsive table view

### Meter Analytics
- View daily usage charts for customers
- Compare usage between two customers
- Date range filtering
- Interactive charts with tooltips

## API Endpoints

### Customers
- `GET /api/customers` - List all customers
- `GET /api/customers/{id}` - Get customer by ID
- `POST /api/customers` - Create customer
- `PUT /api/customers/{id}` - Update customer
- `DELETE /api/customers/{id}` - Delete customer

### Meters
- `GET /api/meters` - List meters (optional account_id filter)
- `GET /api/meters/{id}` - Get meter by ID
- `GET /api/meters/by-account/{account_id}` - Get meters for a customer
- `POST /api/meters` - Create meter record
- `PUT /api/meters/{id}` - Update meter record
- `DELETE /api/meters/{id}` - Delete meter record

## Database Schema

### Customer Table
- `id`: INTEGER PRIMARY KEY
- `name`: VARCHAR
- `account_id`: VARCHAR (UNIQUE)
- `meter_id`: VARCHAR
- `agreement_start_date`: DATE
- `agreement_end_date`: DATE
- `agreement_id`: VARCHAR
- `address`: TEXT

### Meter Table
- `id`: INTEGER PRIMARY KEY
- `account_id`: VARCHAR
- `total_daily_usage_kwh`: NUMERIC(10,2)
- `date`: DATE

## Development

### Backend Development
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm run dev
```

## Environment Variables

### Backend
- `DATABASE_URL`: PostgreSQL connection string (default: `postgresql://postgres:postgres@db:5432/energy_db`)

### Frontend
- `VITE_API_URL`: Backend API URL (default: `http://localhost:8000`)

## Technologies Used

- **Frontend**: React, React Router, Axios, Tailwind CSS, Recharts, Formik, Yup
- **Backend**: FastAPI, SQLAlchemy, Pydantic, PostgreSQL
- **DevOps**: Docker, Docker Compose

## License

MIT
