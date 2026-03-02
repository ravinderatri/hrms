from abc import ABC, abstractmethod

class BaseNotificationChannel(ABC):

    @abstractmethod
    async def send(self, recipient: str, payload: dict):
        pass