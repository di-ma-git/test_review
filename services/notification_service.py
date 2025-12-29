from abc import ABC, abstractmethod
from typing import Dict, Any


class NotificationService(ABC):

    @abstractmethod
    def send_notification(self) -> bool:
        pass

