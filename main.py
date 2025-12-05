from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time
from app.routers import cards, admin, auth
from app.database import init_db
import logging

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="CardForge API",
    version="3.0",
    description="Advanced Credit Card Generator API",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Production এ নির্দিষ্ট domain দিবে
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request timing middleware
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response

# Routers include
app.include_router(auth.router, prefix="/api/v1", tags=["Authentication"])
app.include_router(cards.router, prefix="/api/v1", tags=["Cards"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["Admin"])

# Startup event
@app.on_event("startup")
async def startup_event():
    await init_db()
    logger.info("CardForge API started successfully")

# Health check endpoint
@app.get("/")
async def root():
    return {
        "status": "active",
        "service": "CardForge API",
        "version": "3.0",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": time.time()}

# Error handlers
@app.exception_handler(404)
async def not_found(request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": "Endpoint not found"}
    )

@app.exception_handler(500)
async def server_error(request, exc):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )