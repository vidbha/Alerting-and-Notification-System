"""
The main entry point for the scheduled reminder job.
This script is intended to be run by a scheduler (e.g., a cron job).
"""
import sys
import os

# --- Path Setup ---
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.abspath(os.path.join(current_dir, '..', '..'))
sys.path.append(src_dir)

# --- Real Imports ---
from src.database import SessionLocal
from src.services.notification_dispatcher import NotificationDispatcher
from src.channels.in_app_channel import InAppChannel
from src.channels.email_channel import EmailChannel

def run_reminder_job():
    """
    Initializes services and triggers the notification dispatch process.
    """
    print("=============================================")
    print("Starting reminder job...")
    
    db = SessionLocal() # Create a new database session
    try:
        # 1. Instantiate notification channels with the real DB session
        notification_channels = {
            "IN_APP": InAppChannel(db_session=db),
            "EMAIL": EmailChannel(),
        }

        # 2. Instantiate the dispatcher service
        dispatcher = NotificationDispatcher(db_session=db, channels=notification_channels)

        # 3. Trigger the core logic
        dispatcher.process_and_dispatch_reminders()

    except Exception as e:
        print(f"!!! An error occurred during the reminder job: {e}")
    finally:
        db.close() # Ensure the database session is always closed
        print("Reminder job finished.")
        print("=============================================")

if __name__ == "__main__":
    run_reminder_job()