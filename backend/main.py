import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, patients_routes, consent_routes, admin_routes

# Force Python to look in the current directory and the routers folder
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(current_dir)
sys.path.append(os.path.join(current_dir, "routers"))

# Import the router modules
import auth
import patients_routes

app = FastAPI(title="HealthHub API")

origins = [
    "http://localhost:5173",    # React/Vite default port
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routers
# Note: auth.router already has a prefix="/auth" inside its file
app.include_router(auth.router)
app.include_router(patients_routes.router, prefix="/patients", tags=["Patients"])
app.include_router(consent_routes.router)
app.include_router(admin_routes.router)

@app.get("/")
def read_root():
    return {"status": "HealthHub Backend is Running"}