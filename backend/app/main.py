from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.database.mongodb import connect_to_mongo, close_mongo_connection
from app.database.vector_db import vector_db
from app.routes import auth, chat, voice

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup
    logger.info("Starting MIKA backend...")
    
    # Connect to MongoDB
    await connect_to_mongo()
    
    # Initialize Vector DB (ChromaDB)
    await vector_db.initialize()
    
    logger.info("MIKA backend started successfully!")
    
    yield
    
    # Shutdown
    logger.info("Shutting down MIKA backend...")
    await close_mongo_connection()
    await vector_db.close()
    logger.info("MIKA backend shut down successfully!")

# Create FastAPI app
app = FastAPI(
    title="MIKA Mental Support Bot API",
    description="Backend API for MIKA - Mental support chatbot with voice interaction",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS - ALLOW ALL IN DEVELOPMENT
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(voice.router)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to MIKA Mental Support Bot API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME
    }