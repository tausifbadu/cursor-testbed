---
name: Full Stack Docker Application
overview: Create a full-stack web application with React frontend, FastAPI backend, and PostgreSQL database, all running in Docker containers on localhost. The application will support CRUD operations on Customer and Meter tables, with a modern UI featuring customer management and meter usage charts with comparison functionality.
todos: []
---

# Full Stack Docker Web Application Plan

## Architecture Overview

```
┌─────────────────┐     HTTP/REST     ┌─────────────────┐
│   React App     │ ◄───────────────► │   FastAPI       │
│   (Port 3000)   │                   │   (Port 8000)   │
└─────────────────┘                   └────────┬────────┘
                                               │
                                               │ SQLAlchemy
                                               ▼
                                        ┌──────────────┐
                                        │  PostgreSQL  │
                                        │  (Port 5432) │
                                        └──────────────┘
```

## Project Structure

```
project/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI application entry
│   │   ├── database.py          # SQLAlchemy setup & session
│   │   ├── models.py            # Customer & Meter SQLAlchemy models
│   │   ├── schemas.py           # Pydantic schemas for validation
│   │   └── routes/
│   │       ├── __init__.py
│   │       ├── customers.py     # Customer CRUD endpoints
│   │       └── meters.py        # Meter CRUD endpoints
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   │   ├── CustomerList.jsx
│   │   │   ├── CustomerForm.jsx
│   │   │   ├── MeterChart.jsx
│   │   │   └── Layout/
│   │   │       └── AppLayout.jsx      # Main layout with navigation
│   │   ├── styles/
│   │   │   └── index.css              # Tailwind CSS imports
│   │   ├── constants/
│   │   │   └── colors.js              # Material Design color constants
│   │   ├── pages/
│   │   │   ├── CustomersPage.jsx
│   │   │   └── MetersPage.jsx
│   │   ├── services/
│   │   │   └── api.js           # API client
│   │   ├── App.jsx
│   │   └── index.js
│   ├── package.json
│   ├── tailwind.config.js          # Tailwind configuration
│   ├── postcss.config.js           # PostCSS config for Tailwind
│   ├── Dockerfile
│   └── .dockerignore
├── docker-compose.yml            # Orchestration
├── README.md
└── PLAN.md                       # Project plan and architecture documentation
```

## Database Schema

### Customer Table

- `id`: INTEGER PRIMARY KEY AUTO_INCREMENT
- `name`: VARCHAR
- `account_id`: VARCHAR (UNIQUE, indexed for foreign key)
- `meter_id`: VARCHAR
- `agreement_start_date`: DATE
- `agreement_end_date`: DATE
- `agreement_id`: VARCHAR
- `address`: TEXT

### Meter Table

- `id`: INTEGER PRIMARY KEY AUTO_INCREMENT
- `account_id`: VARCHAR (FOREIGN KEY → Customer.account_id)
- `total_daily_usage_kwh`: DECIMAL/NUMERIC
- `date`: DATE
- Composite index on (account_id, date) for efficient queries

## Implementation Details

### Backend (FastAPI)

**File: `backend/app/models.py`**

- SQLAlchemy models: `Customer` and `Meter`
- Relationship: `Meter.account_id` → `Customer.account_id` (not a SQL foreign key constraint, but logical relationship)
- Indexes on `account_id` fields

**File: `backend/app/schemas.py`**

- Pydantic models for request/response validation:
  - `CustomerBase`, `CustomerCreate`, `CustomerUpdate`, `CustomerResponse`
  - `MeterBase`, `MeterCreate`, `MeterUpdate`, `MeterResponse`
- Date validation, field constraints, error messages

**File: `backend/app/routes/customers.py`**

- `GET /api/customers` - List all customers
- `GET /api/customers/{id}` - Get customer by ID
- `POST /api/customers` - Create customer
- `PUT /api/customers/{id}` - Update customer
- `DELETE /api/customers/{id}` - Delete customer

**File: `backend/app/routes/meters.py`**

- `GET /api/meters` - List meters (with optional account_id filter)
- `GET /api/meters/{id}` - Get meter by ID
- `GET /api/meters/by-account/{account_id}` - Get all meters for a customer
- `POST /api/meters` - Create meter record
- `PUT /api/meters/{id}` - Update meter record
- `DELETE /api/meters/{id}` - Delete meter record

**File: `backend/app/main.py`**

- FastAPI app initialization
- CORS middleware (allow React app)
- Database initialization
- Router registration
- Health check endpoint
- **Swagger UI automatically available at `/docs` endpoint** (FastAPI built-in)
- Alternative ReDoc available at `/redoc`

**File: `backend/Dockerfile`**

- Python 3.11 base image
- Install dependencies
- Run uvicorn server

### Frontend (React)

**Technology Stack:**

- React 18+
- React Router for navigation
- Axios for API calls
- **Tailwind CSS** for utility-first styling
- **Material Design principles** as design system foundation
- **Recharts** for interactive, responsive charts
- Formik + Yup for form validation
- **Material Icons** (via @mui/icons-material or react-icons) for iconography
- Headless UI or custom components styled with Tailwind following Material Design

**File: `frontend/src/pages/CustomersPage.jsx`**

- **UI Design (Material Design + Tailwind CSS):**
  - Custom table styled with Tailwind CSS following Material Design guidelines
  - Material Design elevation (shadow) on cards and containers
  - Header section with "Customers" title (Typography following MD spec)
  - Primary button: "Add Customer" with Material Design button styling (elevated/contained)
  - Search bar with Tailwind input styling and Material Design outlined style
  - Sortable columns with hover states and icons (Material Icons)
  - Action buttons (Edit/Delete) with Material Design icon buttons
  - Modal/Dialog component styled with Tailwind (backdrop, elevation, rounded corners)
  - Material Design spacing system (8px grid) implemented with Tailwind spacing
  - Loading skeleton using Tailwind animations
  - Toast/Snackbar notifications with Material Design styling (bottom positioning, elevation)
  - Material Design color palette (primary: blue, secondary: gray, error: red)
  - Responsive layout with Tailwind breakpoints (sm, md, lg, xl)
- Customer list table with sorting, search functionality
- Create/Edit/Delete operations
- Modal forms for create/edit with validation
- Loading states, error handling

**File: `frontend/src/pages/MetersPage.jsx`**

- **UI Design (Material Design + Tailwind CSS):**
  - Header section with "Meter Usage Analytics" title (Material Design typography)
  - Control panel with custom Select dropdowns styled with Tailwind (Material Design outlined style)
  - Date range picker styled with Tailwind (or use react-datepicker with Tailwind styling)
  - Material Design Chip/Toggle buttons to switch between "Single View" and "Comparison Mode"
  - When in comparison mode, 2 customer selectors side-by-side with Tailwind grid
  - Recharts LineChart with responsive design, tooltips, and legend
  - Chart container with Material Design card styling (elevation, rounded corners) using Tailwind
  - Material Design color palette for chart lines (primary blue, secondary purple/teal)
  - Loading state with Tailwind skeleton animations
  - Empty state message with Material Design typography and icon
- Customer selector dropdown (custom component with Tailwind styling)
- Date range picker (styled with Tailwind following Material Design)
- Comparison mode: select 2 customers
- Chart displaying daily usage (Recharts LineChart)
- Toggle between single customer and comparison view
- Export/download chart option (optional, Material Design icon button)

**File: `frontend/src/components/CustomerForm.jsx`**

- Modal/Dialog component styled with Tailwind CSS (backdrop, elevation, Material Design specs)
- Form fields with Tailwind-styled inputs following Material Design outlined style:
  - Name (required, with label and helper text)
  - Account ID (required, unique)
  - Meter ID
  - Agreement Start Date (DatePicker with Tailwind styling)
  - Agreement End Date (DatePicker with Tailwind styling)
  - Agreement ID
  - Address (textarea with Tailwind styling, multiline)
- Material Design input states: normal, focused, error (with color changes)
- Form validation with Yup schema
- Error messages displayed inline with Material Design error color (red-600)
- Submit (primary, elevated button) and Cancel (text button) with Tailwind styling
- Responsive grid layout using Tailwind Grid (grid-cols-1 md:grid-cols-2)
- Material Design spacing and padding using Tailwind utilities

**File: `frontend/src/components/MeterChart.jsx`**

- Recharts LineChart component
- Responsive container
- Custom tooltip showing date and usage
- Legend with customer names
- X-axis: dates
- Y-axis: kWh usage
- Different line colors for comparison mode

**File: `frontend/src/services/api.js`**

- Axios instance with base URL
- API functions for all CRUD operations
- Error handling and response interceptors
- Request timeout configuration

**File: `frontend/tailwind.config.js`**

- Tailwind CSS configuration
- Content paths for JIT compilation
- Material Design color palette customization
- Custom spacing, typography, and shadows
- Plugin for Material Design components if needed

**File: `frontend/postcss.config.js`**

- PostCSS configuration for Tailwind CSS
- Autoprefixer for browser compatibility

**File: `frontend/Dockerfile`**

- Node.js base image for build
- Multi-stage build: build React app with Tailwind, serve with nginx
- Or use node:alpine with serve, or development mode with react-scripts

### Docker Configuration

**File: `docker-compose.yml`**

- Services:
  - `db`: PostgreSQL 15 (volume for data persistence)
  - `backend`: FastAPI (depends on db, expose port 8000)
  - `frontend`: React (depends on backend, expose port 3000)
- Networks: bridge network for inter-container communication
- Environment variables for database connection
- Health checks

### Key Features

1. **Validation:**

   - Backend: Pydantic models validate all requests
   - Frontend: Form validation with Yup schemas
   - API error responses with detailed messages

2. **Database:**

   - Automatic table creation on startup
   - Connection pooling
   - Transaction support

3. **UI/UX Design (Material Design + Tailwind CSS):**

   - **Design System:** Material Design 3 principles with Tailwind CSS implementation
   - **Color Palette (Material Design + Tailwind):**
     - Primary: Blue (blue-600, blue-700)
     - Secondary: Gray (gray-600, gray-700)
     - Error: Red (red-600, red-700)
     - Success: Green (green-600, green-700)
     - Background: White/Gray-50
     - Text: Gray-900 (primary), Gray-600 (secondary)
   - **Typography:** Material Design typography scale using Tailwind font utilities
     - Headings: font-bold, text-2xl, text-xl, text-lg
     - Body: text-base, text-sm
     - Font family: Inter or Roboto (Material Design font)
   - **Layout:**
     - Navigation bar (AppBar style) with Tailwind styling
     - Container with max-width using Tailwind (max-w-7xl, mx-auto)
     - Cards with Material Design elevation (shadow-md, shadow-lg)
   - **Components (Tailwind CSS + Material Design):**
     - Custom AppBar with Tailwind flexbox and Material Design styling
     - Container with Tailwind padding and max-width
     - Cards with Tailwind rounded-lg, shadow, padding
     - Buttons: primary (bg-blue-600), outlined (border), text (no background)
     - Input fields with Tailwind styling (outlined style with border, focus states)
     - Custom Table with Tailwind table utilities
     - Modal/Dialog with Tailwind backdrop, positioning, shadows
     - Toast/Snackbar with Tailwind animations and positioning
     - Loading spinners/skeletons with Tailwind animations
   - **Form Design:**
     - Clean, organized layouts with Tailwind Grid
     - Field labels, helper text, error messages (Tailwind text utilities)
     - Required field indicators (red asterisk)
     - Date pickers styled with Tailwind
     - Input focus states with Material Design blue border
     - Error states with red border and text
   - **Spacing:** Material Design 8px grid system using Tailwind spacing scale
   - **Elevation:** Material Design shadows using Tailwind shadow utilities
   - **Icons:** Material Icons (from @mui/icons-material or react-icons/material)
   - **Responsive Design:** Tailwind breakpoints (sm:, md:, lg:, xl:)
   - **Animations:** Tailwind transitions and animations for interactions
   - Loading indicators (Tailwind skeleton animations)
   - Error messages (red text, clearly visible)
   - Success notifications (green, non-intrusive toast)

4. **Chart Features:**

   - Daily usage visualization
   - Single customer view
   - Comparison mode (2 customers on same chart)
   - Date range filtering
   - Interactive tooltips

## Environment Variables

- Database: `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_DB`
- Backend: `DATABASE_URL`
- Frontend: `REACT_APP_API_URL` (for API endpoint)

## Documentation Files

**File: `PLAN.md`**

- Complete project plan and architecture documentation
- Database schema definitions
- API endpoint specifications
- UI/UX design guidelines (Material Design + Tailwind CSS)
- Technology stack details
- Development workflow instructions
- This file will be included in the project root directory for reference

## Development Workflow

1. Start all services: `docker-compose up`
2. Access frontend: http://localhost:3000
3. Access backend API: http://localhost:8000
4. **Swagger UI (Interactive API Documentation):** http://localhost:8000/docs

   - Browse all endpoints
   - Test API calls directly from browser
   - View request/response schemas
   - See validation rules

5. **ReDoc (Alternative API Documentation):** http://localhost:8000/redoc