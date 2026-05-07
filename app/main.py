from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from app.routes import router
from app.db import engine, Base
from app import models
import os

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cloud-Based File Analytics System")

# API Routes
app.include_router(router, prefix="/api")

# Ensure static directory exists
os.makedirs("app/static", exist_ok=True)

# Mount static files
app.mount("/static", StaticFiles(directory="app/static"), name="static")

@app.get("/")
def home():
    return FileResponse("app/static/index.html")
