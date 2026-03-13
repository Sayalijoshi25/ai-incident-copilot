# AI Incident Copilot

AI-driven incident monitoring platform that watches logs, detects failures, triggers Slack alerts, and prepares incidents for LLM-based troubleshooting.

---

# Overview

AI Incident Copilot is an experimental DevOps / SRE platform that combines log monitoring, real-time alerting, and AI-assisted troubleshooting.

The goal is to simulate how modern engineering teams can automatically detect operational issues and route incidents to intelligent systems that help diagnose and resolve problems faster.

The current version of the system:

• Monitors application logs continuously  
• Detects failure patterns (ERROR, WARN, TIMEOUT, FAILED)  
• Sends incidents to a FastAPI backend  
• Triggers Slack alerts in real time  

---

# Current Architecture
Application Logs
↓
log_monitor.py
↓
FastAPI API (/log-event)
↓
Slack Alert


This pipeline forms the foundation for a larger **AI-assisted incident response platform**.

---

# Project Structure
ai-incident-copilot
│
├── backend
│ ├── app
│ │ ├── api
│ │ │ └── logs.py
│ │ ├── schemas
│ │ │ └── log_event.py
│ │ ├── services
│ │ │ └── slack_notifier.py
│ │ └── main.py
│ │
│ ├── requirements.txt
│ └── .env
│
├── logs
│ └── app.log
│
├── scripts
│ └── log_monitor.py
│
└── README.md

<img width="204" height="365" alt="Screenshot 2026-03-13 at 12 58 03 PM" src="https://github.com/user-attachments/assets/b686293f-c866-4704-bcf4-77de605c6914" />

---

# Features Implemented

• FastAPI backend API  
• Log event schema validation using Pydantic  
• Continuous log monitoring script  
• Keyword-based incident detection  
• Slack alert integration  
• Secret management using `.env`  
• Git-safe structure with ignored secrets  

---

# Example Incident Flow

1. An application writes an error to the log file  
2. The log monitor detects the error pattern  
3. The event is sent to the FastAPI backend  
4. The backend processes the incident  
5. A Slack alert is sent to the configured channel  

Example Slack Alert:

🚨 Incident Detected

Service: demo-service
Host: local-machine
Level: ERROR
Message: ERROR database connection timeout


---

# How to Run Locally

## 1. Start the Backend

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

Server will run at:
http://127.0.0.1:8000


2. Run the Log Monitor

From the project root:
python scripts/log_monitor.py

The monitor will continuously watch:
logs/app.log


3. Trigger a Test Incident
echo "ERROR database connection timeout" >> logs/app.log


This should trigger:

• API event
• Slack notification


Environment Variables

Create:

backend/.env


Add:

SLACK_WEBHOOK_URL=your_slack_webhook_here

This ensures sensitive configuration is not committed to Git.

Roadmap

Next planned enhancements:

• Incident dashboard UI
• Incident history endpoint
• Sev1 / Sev2 / Sev3 routing
• LLM-based troubleshooting recommendations
• Commands for initial diagnostics
• Remediation suggestions
• Incident storage in database
• Contextual log enrichment
• One-click investigation workflow


Long-Term Vision

This project is evolving toward an AI-assisted incident triage platform where engineers can:

• Receive alerts from logs in real time
• View incidents in a dashboard
• Choose severity level
• Route incidents to the appropriate LLM
• Get crisp root-cause explanations
• Receive diagnostic commands
• Review suggested remediations


Tech Stack

Python
FastAPI
Pydantic
Requests
Slack Incoming Webhooks


Status

Initial monitoring and alerting pipeline is complete.

Dashboard, severity-based routing, and LLM triage are the next major milestones.


Then save and push:

```bash
git add README.md
git commit -m "Add project README"
git push
