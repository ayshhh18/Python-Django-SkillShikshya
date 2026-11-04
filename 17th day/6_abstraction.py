from abc import ABC, abstractmethod

class Notification(ABC):
    @abstractmethod
    def send(self, message) -> str:
        pass

class EmailNotification(Notification):
    def send(self, message) -> str:
        return f"Sending email notification: {message}"

class SMSNotification(Notification):
    def send(self, message) -> str:
        return f"Sending SMS notification: {message}"

for n in [EmailNotification(), SMSNotification()]:
    print(n.send("Class at 7am tomorrow!"))

