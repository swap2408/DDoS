# client_with_command.py
import requests
import time

COMMAND_URL = "http://localhost:5000/command"

while True:
    try:
        cmd = requests.get(COMMAND_URL).text
        if cmd == "PING":
            requests.get("http://localhost:8000")
            print("Executed command")
    except:
        pass
    time.sleep(2)