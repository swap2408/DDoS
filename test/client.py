# client.py
import requests
import time

TARGET = "http://localhost:8000"

while True:
    try:
        requests.get(TARGET)
        print("Request sent")
    except:
        pass
    time.sleep(1)
