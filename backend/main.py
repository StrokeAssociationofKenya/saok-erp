from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, users, patients, programs, finance
from fastapi.staticfiles import StaticFiles
import os, logging

# Configure basic logging for production environment
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("saok-backend")

app = FastAPI(title="SAoK ERP API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[os.getenv("ALLOW_ORIGINS","*").split(",")],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(patients.router, prefix="/api/patients", tags=["patients"])
app.include_router(programs.router, prefix="/api/programs", tags=["programs"])
app.include_router(finance.router, prefix="/api/finance", tags=["finance"])

# Serve frontend static files if present (production build)
frontend_dist = os.path.join(os.path.dirname(__file__), "..", "frontend", "dist")
if os.path.isdir(frontend_dist):
    app.mount("/", StaticFiles(directory=frontend_dist, html=True), name="frontend")
    logger.info("Serving built frontend from %s", frontend_dist)
else:
    @app.get('/')
    async def root():
        return {"service": "SAoK ERP API", "version": "0.1.0"}
