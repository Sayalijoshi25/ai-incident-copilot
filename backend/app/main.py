from fastapi import FastAPI
from app.api.logs import router as logs_router

app = FastAPI(title="AI Incident Copilot")

app.include_router(logs_router)

@app.get("/")
def root():
    return {"message": "AI Incident Copilot backend is running"}

@app.get("/health")
def health():
    return {"status": "ok"}
