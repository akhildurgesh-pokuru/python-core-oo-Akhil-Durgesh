
# Alert System Using Inheritance and Composition

## Problem Statement
Create an alert system that supports different notification
channels and priorities.

Channels:
- Email
- SMS
- Slack

Priorities:
- Urgent
- Normal

First implement using inheritance and then refactor
using composition.

## Version 1: Inheritance

Create separate classes for different alert combinations.

Classes:
- Alert
- EmailAlert
- SmsAlert
- SlackAlert
- UrgentEmailAlert
- UrgentSmsAlert
- UrgentSlackAlert
- NormalEmailAlert

## Version 2: Composition

Create independent channel and priority objects.

Channel Classes:
- SmsChannel
- EmailChannel

Priority Classes:
- Urgent
- Normal

Main Class:
- AlertComposition

## Features
- Send SMS alerts.
- Send email alerts.
- Support urgent and normal priorities.
- Combine channels and priorities independently.
- Avoid unnecessary class creation.

## Concepts Used
- Inheritance
- Composition
- Method Overriding
- Object Composition
- Code Reusability
- Software Design Principles

## Sample Input
```python
AlertComposition(
    channel=SmsChannel(),
    priority=Urgent()
).send('Disk full')

AlertComposition(
    channel=EmailChannel(),
    priority=Normal()
).send('Weekly report')
```

## Sample Output
```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

## Expected Result
Both inheritance and composition implementations
produce the same alert messages.

## Trade-off

Inheritance:
- Easy to understand for simple class hierarchies.
- Creates many subclasses when combinations increase.
- Can become difficult to maintain.

Composition:
- Combines independent objects.
- Reduces the number of classes.
- Makes it easy to add new channels and priorities.
- More flexible and reusable.

## Conclusion
Prefer composition when different features need to
be combined independently.

This avoids class explosion and makes the application
easier to maintain.
