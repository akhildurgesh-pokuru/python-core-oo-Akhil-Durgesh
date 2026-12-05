
import requests

def check_connection():
    """Check whether the requests package is available."""
    print("Requests version:", requests.__version__)
    return True


if __name__ == "__main__":
    check_connection()
