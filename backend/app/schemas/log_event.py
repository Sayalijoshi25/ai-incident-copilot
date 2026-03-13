from pydantic import BaseModel

class LogEvent(BaseModel):
    service_name: str
    host: str
    log_level: str
    message: str
    timestamp: str
