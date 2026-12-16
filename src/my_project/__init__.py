
import requests


def main() -> None:
    response = requests.get("https://example.com", timeout=10)
    print("Status code:", response.status_code)