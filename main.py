"""
Main entry point to run the FastAPI application.
"""
import uvicorn
from src.app import app
from src.database import engine, Base

# Create all database tables based on the models
# This should be done carefully in production (e.g., using Alembic for migrations)
print("Creating database tables...")
Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
    # Run the FastAPI app with Uvicorn
    # reload=True will automatically restart the server on code changes
    uvicorn.run("src.app:app", host="0.0.0.0", port=8001, reload=True)