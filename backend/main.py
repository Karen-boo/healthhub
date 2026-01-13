import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 1. Setup paths
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)
sys.path.append(os.path.join(current_dir, "routers"))

# 2. Define the App FIRST
app = FastAPI(title="HealthHub API")

# 3. Add Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 4. Imports that depend on the path setup
from database import SessionLocal, engine
import models
from seed import seed_database
from routers import auth, patients_routes, consent_routes, admin_routes

# 5. Startup Logic (Table creation + Seeding)
@app.on_event("startup")
def on_startup():
    # This creates the tables in MariaDB if they don't exist
    models.Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()

# 6. Include Routers
app.include_router(auth.router)
app.include_router(patients_routes.router, prefix="/api/patients", tags=["Patients"])
app.include_router(consent_routes.router)
app.include_router(admin_routes.router)

@app.get("/")
def read_root():
    return {"status": "HealthHub Backend is Running"}