
# VERSION 1: INHERITANCE APPROACH

class Alert:
    channel = "ALERT"
    priority = "NORMAL"

    def send(self, message):
        print(f"{self.channel}[{self.priority}]: {message}")


class EmailAlert(Alert):
    channel = "EMAIL"


class SmsAlert(Alert):
    channel = "SMS"


class SlackAlert(Alert):
    channel = "SLACK"


class UrgentEmailAlert(EmailAlert):
    priority = "URGENT"


class UrgentSmsAlert(SmsAlert):
    priority = "URGENT"


class UrgentSlackAlert(SlackAlert):
    priority = "URGENT"


class NormalEmailAlert(EmailAlert):
    priority = "NORMAL"


# VERSION 2: COMPOSITION APPROACH

class SmsChannel:
    def send(self, message):
        return f"SMS: {message}"


class EmailChannel:
    def send(self, message):
        return f"EMAIL: {message}"


class Urgent:
    label = "URGENT"


class Normal:
    label = "NORMAL"


class AlertComposition:
    def __init__(self, channel, priority):
        self.channel = channel
        self.priority = priority

    def send(self, message):
        channel_message = self.channel.send(message)
        channel_name, content = channel_message.split(": ", 1)

        print(
            f"{channel_name}[{self.priority.label}]: {content}"
        )


# Main Program

# Inheritance version
UrgentSmsAlert().send('Disk full')
NormalEmailAlert().send('Weekly report')

# Composition version
alert1 = AlertComposition(SmsChannel(), Urgent())
alert2 = AlertComposition(EmailChannel(), Normal())

alert1.send('Disk full')
alert2.send('Weekly report')
