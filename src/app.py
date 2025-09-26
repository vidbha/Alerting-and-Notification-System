"""
The main FastAPI application file.

This script initializes the FastAPI app, includes the API routers,
and defines any application-wide configurations or middleware.
"""
from fastapi import FastAPI
from src.api import admin_routes, user_routes, analytics_routes

# Create the FastAPI app instance
app = FastAPI(
    title="Alerting & Notification Platform API",
    description="A system for managing and delivering alerts to users.",
    version="1.0.0",
)

# --- Include API Routers ---
# This is where you connect the routes defined in other files to the main app.
print("Including API routers...")
app.include_router(admin_routes.router)
app.include_router(user_routes.router)
app.include_router(analytics_routes.router)

# --- Application-wide Setup (Placeholder) ---
# In a real application, you would initialize your database connection here.
# For example:
#
# from .database import engine, Base
# Base.metadata.create_all(bind=engine)
#
# You would also set up dependency injection overrides to use real services
# instead of the mock placeholders.
print("Application setup complete (placeholders).")


# --- Root Endpoint ---
@app.get("/", tags=["Health Check"])
async def read_root():
    """
    A simple health check endpoint to confirm the API is running.
    """
    return {"status": "ok", "message": "Welcome to the Alerting & Notification Platform API!"}