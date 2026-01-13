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

## Testing, Security, and Performance Plan

### Overview

This section outlines comprehensive testing strategies including unit tests, integration tests, test data management, security testing, and performance testing for the Energy Management API.

### Project Structure Updates

```
project/
├── backend/
│   ├── app/
│   │   └── ... (existing files)
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py              # Pytest configuration and fixtures
│   │   ├── test_customers.py        # Customer API tests
│   │   ├── test_meters.py            # Meter API tests
│   │   ├── test_security.py         # Security tests
│   │   ├── test_performance.py      # Performance tests
│   │   └── fixtures/
│   │       ├── __init__.py
│   │       ├── customer_fixtures.py # Customer test data
│   │       └── meter_fixtures.py    # Meter test data
│   ├── scripts/
│   │   ├── seed_test_data.py       # Script to populate test data
│   │   └── load_test_data.sql      # SQL seed data
│   ├── requirements.txt
│   ├── requirements-dev.txt         # Development dependencies
│   └── pytest.ini                   # Pytest configuration
```

### 1. Test Cases for All APIs

#### Testing Framework Setup

**File: `backend/requirements-dev.txt`**
- pytest==7.4.3
- pytest-asyncio==0.21.1
- pytest-cov==4.1.0
- httpx==0.25.2 (for async HTTP testing)
- faker==20.1.0 (for generating test data)
- factory-boy==3.3.0 (for model factories)

**File: `backend/pytest.ini`**
- Test discovery patterns
- Coverage configuration
- Test markers (unit, integration, security, performance)
- Output formatting

**File: `backend/tests/conftest.py`**
- Test database setup/teardown
- FastAPI test client fixture
- Database session fixture
- Authentication fixtures (if needed)
- Common test utilities

#### Customer API Test Cases

**File: `backend/tests/test_customers.py`**

**GET /api/customers Tests:**
- Test get all customers (empty database)
- Test get all customers (with data)
- Test pagination (skip/limit)
- Test response structure validation
- Test with large dataset (performance)

**GET /api/customers/{id} Tests:**
- Test get customer by valid ID
- Test get customer by invalid ID (404)
- Test get customer with non-existent ID
- Test response schema validation

**POST /api/customers Tests:**
- Test create customer with valid data
- Test create customer with missing required fields (name, account_id)
- Test create customer with duplicate account_id (400)
- Test create customer with invalid date range (end_date < start_date)
- Test create customer with invalid data types
- Test create customer with SQL injection attempts
- Test create customer with XSS attempts in text fields
- Test create customer with very long strings (max length validation)
- Test create customer with special characters
- Test response status code (201)
- Test response schema validation

**PUT /api/customers/{id} Tests:**
- Test update customer with valid data
- Test update customer with partial data
- Test update non-existent customer (404)
- Test update customer with duplicate account_id (400)
- Test update customer with invalid date range
- Test update customer with invalid data types
- Test update customer with empty payload
- Test response schema validation

**DELETE /api/customers/{id} Tests:**
- Test delete existing customer (204)
- Test delete non-existent customer (404)
- Test delete customer and verify cascade behavior (meters)

#### Meter API Test Cases

**File: `backend/tests/test_meters.py`**

**GET /api/meters Tests:**
- Test get all meters (empty database)
- Test get all meters (with data)
- Test pagination (skip/limit)
- Test filter by account_id
- Test filter by non-existent account_id
- Test response structure validation

**GET /api/meters/{id} Tests:**
- Test get meter by valid ID
- Test get meter by invalid ID (404)
- Test response schema validation

**GET /api/meters/by-account/{account_id} Tests:**
- Test get meters for existing account_id
- Test get meters for non-existent account_id (empty list)
- Test pagination
- Test date ordering (descending)
- Test response structure validation

**POST /api/meters Tests:**
- Test create meter with valid data
- Test create meter with non-existent account_id (400)
- Test create meter with duplicate date for same account_id (400)
- Test create meter with negative usage (validation)
- Test create meter with zero usage (edge case)
- Test create meter with very large usage value
- Test create meter with invalid date format
- Test create meter with future date (business logic validation)
- Test create meter with missing required fields
- Test create meter with SQL injection attempts
- Test response status code (201)
- Test response schema validation

**PUT /api/meters/{id} Tests:**
- Test update meter with valid data
- Test update meter with partial data
- Test update non-existent meter (404)
- Test update meter with non-existent account_id (400)
- Test update meter with duplicate date (400)
- Test update meter with invalid usage values
- Test response schema validation

**DELETE /api/meters/{id} Tests:**
- Test delete existing meter (204)
- Test delete non-existent meter (404)

#### Integration Tests

**File: `backend/tests/test_integration.py`**
- Test complete customer lifecycle (create, read, update, delete)
- Test meter creation with customer dependency
- Test customer deletion with associated meters
- Test concurrent requests
- Test transaction rollback on errors
- Test database connection pooling

### 2. Test Data Creation

#### Test Data Fixtures

**File: `backend/tests/fixtures/customer_fixtures.py`**
- Factory for Customer model
- Predefined customer test data sets:
  - Valid customer data
  - Edge cases (min/max length, special characters)
  - Invalid data sets for negative testing
- Helper functions to generate customer data

**File: `backend/tests/fixtures/meter_fixtures.py`**
- Factory for Meter model
- Predefined meter test data sets:
  - Valid meter readings
  - Date ranges for testing
  - Usage patterns (daily, weekly, monthly)
- Helper functions to generate meter data

#### Seed Data Script

**File: `backend/scripts/seed_test_data.py`**
- Script to populate database with realistic test data
- Generate multiple customers (10-50)
- Generate meter readings for each customer:
  - Daily readings for past 30-90 days
  - Various usage patterns
  - Edge cases (zero usage, high usage)
- Command-line interface for data generation
- Options to clear existing data before seeding
- Support for different data volumes (small, medium, large)

**Usage:**
```bash
python scripts/seed_test_data.py --customers 20 --days 60 --clear
```

**File: `backend/scripts/load_test_data.sql`**
- SQL script with sample data
- Can be loaded directly into database
- Includes customers and meter readings
- Useful for manual testing and demos

#### Test Data Management

- Use test database (separate from development)
- Automatic cleanup after tests (fixtures)
- Database transactions for test isolation
- Factory pattern for generating test data
- Faker library for realistic random data

### 3. API Security Testing

**File: `backend/tests/test_security.py`**

#### Input Validation Security Tests

**SQL Injection Tests:**
- Test SQL injection in account_id field
- Test SQL injection in name field
- Test SQL injection in address field
- Test SQL injection in query parameters
- Verify parameterized queries are used

**XSS (Cross-Site Scripting) Tests:**
- Test XSS payloads in text fields
- Test script tags in input fields
- Test HTML injection attempts
- Verify output encoding

**Path Traversal Tests:**
- Test path traversal in file operations (if any)
- Test directory traversal attempts

**Command Injection Tests:**
- Test command injection in input fields
- Test system command execution attempts

#### Authentication & Authorization Tests

**Current State:** APIs are currently unauthenticated
**Future Security Enhancements:**
- Test JWT token validation
- Test token expiration
- Test invalid token handling
- Test role-based access control (if implemented)
- Test API key authentication (if implemented)

#### Data Validation Security Tests

**Input Length Tests:**
- Test maximum length validation
- Test buffer overflow attempts
- Test very large payloads

**Data Type Validation:**
- Test type coercion attacks
- Test invalid data types
- Test null/undefined handling

**Business Logic Security:**
- Test unauthorized data access
- Test privilege escalation attempts
- Test data manipulation attempts

#### Rate Limiting Tests (Future)

- Test rate limit enforcement
- Test rate limit bypass attempts
- Test DDoS protection

#### Security Headers Tests

- Test CORS configuration
- Test security headers (X-Content-Type-Options, X-Frame-Options, etc.)
- Test HTTPS enforcement (in production)

#### Dependency Security

- Use tools like `safety` or `pip-audit` to check for vulnerable dependencies
- Regular dependency updates
- Security scanning in CI/CD

### 4. API Performance Testing

**File: `backend/tests/test_performance.py`**

#### Load Testing

**Tools:**
- Locust (Python-based load testing)
- Apache JMeter (alternative)
- k6 (alternative)

**Test Scenarios:**

**1. Customer API Load Tests:**
- GET /api/customers:
  - 100 concurrent users
  - 1000 requests per second
  - Response time < 200ms (p95)
  - Success rate > 99%
- POST /api/customers:
  - 50 concurrent users
  - 500 requests per second
  - Response time < 300ms (p95)
- GET /api/customers/{id}:
  - 200 concurrent users
  - 2000 requests per second
  - Response time < 100ms (p95)

**2. Meter API Load Tests:**
- GET /api/meters:
  - 100 concurrent users
  - 1000 requests per second
  - Response time < 200ms (p95)
- GET /api/meters/by-account/{account_id}:
  - 150 concurrent users
  - 1500 requests per second
  - Response time < 150ms (p95)
- POST /api/meters:
  - 50 concurrent users
  - 500 requests per second
  - Response time < 300ms (p95)

#### Stress Testing

- Gradually increase load until system breaks
- Identify maximum capacity
- Test system recovery after stress
- Memory leak detection
- Database connection pool exhaustion

#### Endurance Testing

- Run tests for extended periods (1-24 hours)
- Monitor memory usage over time
- Check for resource leaks
- Database connection stability

#### Performance Benchmarks

**Target Metrics:**
- API response time (p50, p95, p99)
- Throughput (requests per second)
- Error rate (< 0.1%)
- Database query performance
- Memory usage
- CPU usage

**Performance Test Scenarios:**

1. **Baseline Performance:**
   - Single user, single request
   - Measure baseline response times

2. **Normal Load:**
   - 50 concurrent users
   - Simulate normal usage patterns

3. **Peak Load:**
   - 200 concurrent users
   - Simulate peak usage

4. **Spike Load:**
   - Sudden increase from 50 to 500 users
   - Test system resilience

#### Database Performance Tests

- Test query performance with large datasets (10K, 100K, 1M records)
- Test index effectiveness
- Test pagination performance
- Test complex queries (filtering, sorting)
- Test database connection pooling

#### Optimization Areas

- Database query optimization
- Response caching (if implemented)
- Connection pooling tuning
- API response compression
- Pagination efficiency

### Test Execution Strategy

#### Local Development

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_customers.py

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test markers
pytest -m unit
pytest -m integration
pytest -m security
pytest -m performance
```

#### CI/CD Integration

- Run tests on every commit
- Run security tests daily
- Run performance tests on release
- Generate test reports
- Fail build on test failures

#### Docker Test Environment

**File: `docker-compose.test.yml`**
- Separate test database
- Test service configuration
- Isolated test environment

### Test Coverage Goals

- **Unit Tests:** > 80% code coverage
- **Integration Tests:** All API endpoints covered
- **Security Tests:** All security scenarios covered
- **Performance Tests:** All critical endpoints benchmarked

### Test Data Volume Recommendations

- **Small Dataset:** 10 customers, 300 meter readings
- **Medium Dataset:** 50 customers, 1,500 meter readings
- **Large Dataset:** 200 customers, 6,000 meter readings
- **Stress Test Dataset:** 1,000 customers, 30,000 meter readings

### Reporting

- HTML coverage reports
- Performance test reports (response times, throughput)
- Security test reports (vulnerabilities found)
- Test execution summaries
- Historical performance trends