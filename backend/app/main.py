from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import init_db
from .routes import customers, meters

app = FastAPI(
    title="Energy Management API",
    description="API for managing customers and meter readings",
    version="1.0.0"
)

# CORS middleware to allow React app
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://frontend:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database tables
@app.on_event("startup")
def startup_event():
    init_db()

# Include routers
app.include_router(customers.router)
app.include_router(meters.router)

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
def root():
    return {
        "message": "Energy Management API",
        "docs": "/docs",
        "redoc": "/redoc"
    }
