# Flexible Notification Dispatch System Using Python

## Project Description

This Python program demonstrates a flexible notification dispatch system that generates individual notification records for multiple recipients. It accepts a notification channel, message, multiple recipients, priority level, and additional metadata.

The program uses `*args` and `**kwargs` to handle a variable number of recipients and additional keyword arguments. It creates a separate dictionary for each recipient while maintaining the same notification details and metadata.

## Key Features

- **Notification Channel:** Accepts notification channels such as SMS, Email, or Push notifications.
- **Message Handling:** Accepts the notification message that needs to be dispatched.
- **Multiple Recipients:** Uses `*recipients` to accept any number of recipients.
- **Priority Management:** Uses a default priority of `normal`, which can be changed when calling the function.
- **Flexible Metadata:** Uses `**metadata` to accept additional keyword arguments such as region, department, or service name.
- **Dictionary Unpacking:** Uses `**metadata` to copy additional metadata into every dispatch record.
- **List Comprehension:** Generates one notification record for each recipient.
- **Return Type:** Returns a list of dictionaries containing notification details.

## Function Definition

```python
def notify(channel, message, *recipients,
           priority='normal', **metadata) -> list[dict]:
```

## Sample Input

```python
notify(
    'sms',
    'Server down',
    'ops1',
    'ops2',
    priority='high',
    region='south'
)
```

## Sample Output

```python
[
    {'channel': 'sms', 'to': 'ops1', 'msg': 'Server down',
     'priority': 'high', 'region': 'south'},

    {'channel': 'sms', 'to': 'ops2', 'msg': 'Server down',
     'priority': 'high', 'region': 'south'}
]
```

## How It Works

1. The `notify()` function accepts the notification channel and message as required positional arguments.
2. The `*recipients` parameter collects multiple recipient names into a tuple.
3. The `priority` parameter uses `normal` as its default value but allows the caller to specify a different priority.
4. The `**metadata` parameter collects additional keyword arguments into a dictionary.
5. List comprehension iterates through each recipient and creates an individual notification record.
6. Dictionary unpacking (`**metadata`) copies the metadata into every notification record.
7. Finally, the function returns a list containing all generated dispatch records.

## Concepts Used

- Python Functions
- Variable-Length Positional Arguments (`*args`)
- Variable-Length Keyword Arguments (`**kwargs`)
- Keyword-Only Arguments
- Default Arguments
- List Comprehension
- Dictionaries
- Dictionary Unpacking (`**`)
- Type Hints
- Tuple and Dictionary Handling

## Industry Application

This logic can be used in:

- SMS notification systems.
- Email notification services.
- Server monitoring and alert systems.
- Cloud infrastructure monitoring.
- Employee communication platforms.
- Automated incident management systems.

## Conclusion

This program demonstrates how `*args` and `**kwargs` make Python functions flexible by allowing them to accept a variable number of recipients and additional metadata. It creates individual dispatch records while maintaining consistent notification details across all recipients.

## Learning Outcome

Understanding variable-length positional arguments, variable-length keyword arguments, keyword-only parameters, dictionary unpacking, and list comprehension. These concepts are useful when developing flexible internal APIs and notification management systems.