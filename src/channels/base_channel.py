"""
Defines the interface for all notification channels.

This module uses Python's Abstract Base Class (ABC) to create a formal
contract for notification channels, which is the core of the Strategy Pattern.
Any new notification channel (e.g., Email, SMS) must inherit from
INotificationChannel and implement the `send` method.
"""
from abc import ABC, abstractmethod

# --- Placeholder Imports for Type Hinting ---
# In a real application, you would import your actual User and Alert models.
# from src.models.user import User
# from src.models.alert import Alert
from src.models.user import User
from src.models.alert import Alert
# --- End Placeholder Imports ---


class INotificationChannel(ABC):
    """
    Abstract Base Class (Interface) for notification channels.

    The NotificationDispatcher uses this interface to send notifications without
    needing to know the concrete implementation of the channel.
    """

    @abstractmethod
    def send(self, user: User, alert: Alert) -> None:
        """
        Sends a notification to a specified user.

        Each concrete implementation of this class will define the specific
        logic for sending a notification via its channel (e.g., creating a
        database record, calling an email API, etc.).

        Args:
            user: The user object representing the recipient.
            alert: The alert object containing the message details.

        Raises:
            NotImplementedError: If the method is not implemented by the subclass.
        """
        raise NotImplementedError
