"""
A script to populate the database with initial seed data.

Run this script once after creating the database tables to insert
predefined teams and users for testing and demonstration purposes.
"""
import sys
import os

# --- Path Setup ---
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

# --- Real Imports ---
from src.database import SessionLocal, engine, Base
from src.models.user import User, Team

# --- The Data to Be Seeded ---
TEAMS_DATA = [
    {"name": "Engineering"},
    {"name": "Marketing"},
    {"name": "Product"},
    {"name": "Support"},
]

USERS_DATA = [
    {"name": "Admin User", "email": "admin@example.com", "team_name": "Engineering"},
    {"name": "Alice Smith", "email": "alice@example.com", "team_name": "Engineering"},
    {"name": "Bob Johnson", "email": "bob@example.com", "team_name": "Marketing"},
    {"name": "Charlie Brown", "email": "charlie@example.com", "team_name": "Product"},
]

def seed_data():
    """
    Populates the database with teams and users.
    """
    # Create tables if they don't exist
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    print("Starting to seed data with a real database session...")
    try:
        # Create Teams
        team_map = {}
        for team_info in TEAMS_DATA:
            existing_team = db.query(Team).filter_by(name=team_info["name"]).first()
            if not existing_team:
                new_team = Team(name=team_info["name"])
                db.add(new_team)
                print(f"Adding Team: {new_team.name}")
                db.flush() # Use flush to get the ID before commit
                team_map[new_team.name] = new_team
            else:
                team_map[existing_team.name] = existing_team
        
        db.commit()

        # Create Users
        for user_info in USERS_DATA:
            existing_user = db.query(User).filter_by(email=user_info["email"]).first()
            if not existing_user:
                team_name = user_info.get("team_name")
                team = team_map.get(team_name)
                
                new_user = User(
                    name=user_info["name"],
                    email=user_info["email"],
                    team_id=team.id if team else None
                )
                db.add(new_user)
                print(f"Adding User: {new_user.name}")
        
        db.commit()
        print("Data seeding completed successfully!")

    except Exception as e:
        print(f"An error occurred during data seeding: {e}")
    finally:
        print("Closing database session.")
        db.close()

if __name__ == "__main__":
    seed_data()

### ## Now, for the Final Time: A Clean Run
