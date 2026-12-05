
import requests
import urllib3

def check_security_setup():
    print("Application is running successfully!")

    print("Requests version:", requests.__version__)
    print("urllib3 version:", urllib3.__version__)

    response = requests.get(
        "https://example.com",
        timeout=10
    )

    print("HTTP Status Code:", response.status_code)


if __name__ == "__main__":
    check_security_setup()
