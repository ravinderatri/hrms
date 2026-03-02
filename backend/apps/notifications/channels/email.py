from .base import BaseNotificationChannel

class EmailNotificationChannel(BaseNotificationChannel):

    async def send(self, recipient: str, payload: dict):
        print(f"Sending email to {recipient} with data {payload}")