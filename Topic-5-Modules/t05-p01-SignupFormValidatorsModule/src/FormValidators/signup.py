
from validators import is_valid_email, is_strong_password


# Validate email and password during user signup
def signup(email, password):
    errors = []

    if not is_valid_email(email):
        errors.append("invalid_email")

    if not is_strong_password(password):
        errors.append("weak_password")

    return {
        "ok": len(errors) == 0,
        "errors": errors
    }


# Sample inputs
print(signup('asha@x.com', 'Passw0rd!'))
print(signup('asha', 'abc'))
