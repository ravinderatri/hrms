from .channels.email import EmailNotificationChannel
from .channels.push import PushNotificationChannel

class NotificationDispatcher:

    def __init__(self):
        self.channels = [
            EmailNotificationChannel(),
            PushNotificationChannel(),
        ]

    async def notify(self, user_email: str, event: str, payload: dict):
        for channel in self.channels:
            await channel.send(user_email, payload)