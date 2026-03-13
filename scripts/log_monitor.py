import time
import requests

LOG_FILE = "logs/app.log"
API_URL = "http://127.0.0.1:8000/log-event"


def follow(file):
    file.seek(0, 2)
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.5)
            continue
        yield line


def process_log(line):
    keywords = ["ERROR", "WARN", "TIMEOUT", "FAILED"]
    matched_level = None

    for key in keywords:
        if key in line.upper():
            matched_level = key
            break

    if matched_level:
        payload = {
            "service_name": "demo-service",
            "host": "local-machine",
            "log_level": matched_level,
            "message": line.strip(),
            "timestamp": str(time.time())
        }

        try:
            response = requests.post(API_URL, json=payload)
            print("Sent incident:", response.json())
        except Exception as e:
            print("Failed to send log:", e)

with open(LOG_FILE, "r") as logfile:
    loglines = follow(logfile)
    for line in loglines:
        process_log(line)
