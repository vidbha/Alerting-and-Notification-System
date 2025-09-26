"""
Concrete implementation of the notification channel for Email delivery.

NOTE: This is a placeholder for future implementation.
"""
from .base_channel import INotificationChannel

# --- Placeholder Imports for Type Hinting ---
# In a real application, you would import your actual User and Alert models.
# from src.models.user import User
# from src.models.alert import Alert
from src.models.user import User
from src.models.alert import Alert
# --- End Placeholder Imports ---


class EmailChannel(INotificationChannel):
    """
    Implements the INotificationChannel interface for sending emails.

    This class demonstrates how the system can be extended. The "send" logic
    here would involve integrating with an email service provider like
    SendGrid, AWS SES, or a standard SMTP server.
    """

    def __init__(self, api_key: str = None, mail_server: str = None):
        """
        Initializes the email channel with necessary configurations.

        Args:
            api_key: The API key for a third-party email service.
            mail_server: The address of an SMTP server.
        """
        self.api_key = api_key
        self.mail_server = mail_server
        print("[EmailChannel] Initialized (Future Scope).")

    def send(self, user: User, alert: Alert) -> None:
        """
        "Sends" a notification via email.

        This method fulfills the contract of the INotificationChannel interface.
        In a real implementation, this would make an API call to an email service.

        Args:
            user: The user object, which must contain an email address.
            alert: The alert object containing the message title and body.
        """
        try:
            # For now, we simulate the action with a detailed print statement.
            print(
                f"    -> [EmailChannel] Simulating sending email to '{user.name}' at '{user.email}'..."
            )
            print(f"       Subject: [ALERT] {alert.title}")
            print(f"       Body: {alert.message}")
            print("    -> [EmailChannel] Email sent successfully (simulation).")

        except Exception as e:
            # In a real app, handle exceptions from the email service API.
            print(f"    -> [EmailChannel] FAILED to send email to {user.email}. Error: {e}")
            raise