from fastapi import APIRouter
from app.schemas.log_event import LogEvent
from app.services.slack_notifier import send_slack_alert

router = APIRouter()


@router.post("/log-event")
def receive_log_event(log_event: LogEvent):
    print("Received log event:", log_event.dict())

    slack_status = send_slack_alert(
        service_name=log_event.service_name,
        host=log_event.host,
        log_level=log_event.log_level,
        message=log_event.message,
        timestamp=log_event.timestamp
    )

    return {
        "status": "received",
        "service": log_event.service_name,
        "level": log_event.log_level,
        "message": log_event.message,
        "slack_status": slack_status
    }
