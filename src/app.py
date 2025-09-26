"""
The main FastAPI application file.

This script initializes the FastAPI app, includes the API routers,
and defines any application-wide configurations or middleware.
"""
from fastapi import FastAPI
from src.api import admin_routes, user_routes, analytics_routes
app = FastAPI(
    title="Alerting & Notification Platform API",
    description="A system for managing and delivering alerts to users.",
    version="1.0.0",
)
print("Including API routers...")
app.include_router(admin_routes.router)
app.include_router(user_routes.router)
app.include_router(analytics_routes.router)
print("Application setup complete (placeholders).")
@app.get("/", tags=["Health Check"])
async def read_root():
    """
    A simple health check endpoint to confirm the API is running.
    """
    return {"status": "ok", "message": "Welcome to the Alerting & Notification Platform API!"}