

class Notification:
    def __init__(self,recipient):
        self.recipient=recipient

    def send(self,message):

        raise NotImplementedError("Subclasses must implement send ()")
    
    def log_and_send(self,message):

        print(f"Sending to {self.recipient}...")
        return self.send(message)


class EmailNotification(Notification):
    def __init__(self, recipient, subject):
        super().__init__(recipient)   # runs Notification.__init__(self, recipient)
        self.subject = subject

    def send(self, message):          # overrides Notification.send()
        return f"EMAIL [{self.subject}] to {self.recipient}: {message}"

class SMSNotification(Notification):
    def send(self, message):          # inherits __init__ from Notification automatically!
        return f"SMS to {self.recipient}: {message}"



# You can also use super().method_name() inside any overridden method to extend the parent's logic instead of completely replacing it:

class PriorityEmail(EmailNotification):
    def send(self, message):
        base_result = super().send(message)
        return f"[URGENT] {base_result}"


def broadcast(channels, message):
    for ch in channels:
        print(ch.send(message))   # works for Email, SMS, PriorityEmail alike!

channels = [
    EmailNotification("suvir@mail.com", "Welcome"),
    SMSNotification("+91-99999"),
]
broadcast(channels, "Hello!")