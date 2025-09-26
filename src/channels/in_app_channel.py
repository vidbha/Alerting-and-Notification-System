"""
Concrete implementation of the notification channel for In-App delivery.
"""
from sqlalchemy.orm import Session

# --- Real Imports ---
from .base_channel import INotificationChannel
from src.models.user import User
from src.models.alert import Alert

class InAppChannel(INotificationChannel):
    """
    Implements the INotificationChannel interface for In-App notifications.
    """
    def __init__(self, db_session: Session):
        """
        Initializes the channel. The db_session is passed in but not directly
        used by this channel, as the dispatcher handles DB writes.
        """
        self.db_session = db_session

    def send(self, user: User, alert: Alert) -> None:
        """
        "Sends" an in-app notification.

        For this channel, the primary actions (creating a delivery log and
        updating the user's preference) are already handled by the dispatcher.
        This method's role is to simply confirm the action is happening.
        In a more complex system, it might connect to a WebSocket to push
        a live notification to the user's browser.
        """
        try:
            # The actual database record creation is handled by the NotificationDispatcher.
            # This method just needs to confirm that the send operation for this channel was invoked.
            print(
                f"    -> [InAppChannel] Dispatching In-App notification for user '{user.name}' "
                f"for alert '{alert.title}'."
            )
        except Exception as e:
            print(f"    -> [InAppChannel] FAILED during in-app dispatch for user {user.id}. Error: {e}")
            raise