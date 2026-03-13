import os
import requests
from dotenv import load_dotenv

load_dotenv()

SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")


def send_slack_alert(service_name, host, log_level, message, timestamp):
    payload = {
        "text": (
            f"🚨 Incident Detected\n"
            f"Service: {service_name}\n"
            f"Host: {host}\n"
            f"Level: {log_level}\n"
            f"Time: {timestamp}\n"
            f"Message: {message}"
        )
    }

    try:
        response = requests.post(SLACK_WEBHOOK_URL, json=payload)
        return response.status_code
    except Exception as e:
        print("Slack notification failed:", e)
        return None
