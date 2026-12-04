
def notify(channel, message, *recipients, priority='normal', **metadata) -> list[dict]:

    # Create a separate dispatch record for each recipient
    records = [
        {
            'channel': channel,
            'to': recipient,
            'msg': message,
            'priority': priority,
            **metadata
        }
        for recipient in recipients
    ]

    return records


# Function call
result = notify(
    'sms',
    'Server down',
    'ops1',
    'ops2',
    priority='high',
    region='south'
)

# Display dispatch records
print(result)
