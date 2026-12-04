
import re


# Validate whether the given text is a valid email address
def is_valid_email(text):
    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, text))


# Validate password strength based on required conditions
def is_strong_password(text):
    if len(text) < 8:
        return False

    if not re.search(r'[A-Z]', text):
        return False

    if not re.search(r'\d', text):
        return False

    if not re.search(r'[^a-zA-Z0-9]', text):
        return False

    return True
