from .base import BaseNotificationChannel

class PushNotificationChannel(BaseNotificationChannel):

    async def send(self, recipient: str, payload: dict):
        print(f"Sending push notification to {recipient}")