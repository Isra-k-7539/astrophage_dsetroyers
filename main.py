"""
LunarAI - Chandrayaan-2 Ice Detection Platform
Main FastAPI Application
"""

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import routers
from api.auth import router as auth_router
from api.ice_detection import router as ice_detection_router
from api.landing_sites import router as landing_sites_router
from api.rover_planning import router as rover_planning_router
from api.hazard_detection import router as hazard_detection_router
from api.ai_assistant import router as ai_assistant_router
from api.mission_control import router as mission_control_router
from api.reports import router as reports_router
from api.visualization import router as visualization_router
from api.training import router as training_router
from api.psr_analysis import router as psr_analysis_router

# Import database
from database.postgres import engine, Base

# Security
security = HTTPBearer()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager"""
    # Startup
    print("Starting Astrophage Destroyer Platform...")
    print("Connecting to database...")
    
    # Create SQLite tables
    Base.metadata.create_all(bind=engine)
    print("SQLite database initialized successfully")
    
    yield
    
    # Shutdown
    print("Shutting down LunarAI Platform...")
    engine.dispose()

# Create FastAPI app
app = FastAPI(
    title="Astrophage Destroyer Platform",
    description="AI-Powered Decision Support Platform for Lunar Ice Detection, Landing Site Selection, and Autonomous Rover Navigation",
    version="2.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "http://localhost:3000").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])
app.include_router(ice_detection_router, prefix="/api/ice-detection", tags=["Ice Detection"])
app.include_router(landing_sites_router, prefix="/api/landing-sites", tags=["Landing Sites"])
app.include_router(rover_planning_router, prefix="/api/rover-planning", tags=["Rover Planning"])
app.include_router(hazard_detection_router, prefix="/api/hazard-detection", tags=["Hazard Detection"])
app.include_router(ai_assistant_router, prefix="/api/ai-assistant", tags=["AI Assistant"])
app.include_router(mission_control_router, prefix="/api/mission-control", tags=["Mission Control"])
app.include_router(reports_router, prefix="/api/reports", tags=["Reports"])
app.include_router(visualization_router, prefix="/api/visualization", tags=["Visualization"])
app.include_router(training_router, prefix="/api/training", tags=["Training"])
app.include_router(psr_analysis_router, prefix="/api/psr-analysis", tags=["PSR Analysis"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "LunarAI Platform - Chandrayaan-2 Ice Detection and Mission Planning",
        "version": "2.0.0",
        "status": "operational",
        "endpoints": {
            "docs": "/docs",
            "api": "/api",
            "nasa": "/nasa"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "databases": {
            "sqlite": "connected"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
