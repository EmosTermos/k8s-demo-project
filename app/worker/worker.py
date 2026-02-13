import os
import time
import requests

API_URL = os.getenv("WORKER_API_URL", "http://api:8000/items/1")
INTERVAL = int(os.getenv("WORKER_INTERVAL_SEC", "5"))


def main():
    while True:
        try:
            r = requests.get(API_URL, timeout=2)
            print(f"[worker] GET {API_URL} -> {r.status_code} {r.text[:120]}")
        except Exception as e:
            print(f"[worker] error: {e}")
        time.sleep(INTERVAL)


if __name__ == "__main__":
    main()
