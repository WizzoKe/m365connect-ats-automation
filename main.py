# app/main.py
import os
import asyncio
from typing import Optional

import uvicorn
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

from manatal_client import get_application, post_application_action
from app.utils import (
    extract_candidate_text_from_appdata,
    extract_job_text_from_appdata,
    log_audit,
)
from app.scoring import llm_score_candidate, map_score_to_action

app = FastAPI(title="Manatal AI Screening Webhook")

WEBHOOK_SECRET = os.environ.get("SECRET_WEBHOOK_TOKEN")

class WebhookPayload(BaseModel):
    application_id: str
    event: Optional[str] = None

@app.post("/webhook")
async def webhook(payload: WebhookPayload, x_secret: str = Header(None)):
    if x_secret != WEBHOOK_SECRET:
        raise HTTPException(status_code=403, detail="Invalid webhook secret")
    asyncio.create_task(process_application(payload.application_id))
    return {"status": "queued"}

async def process_application(application_id: str):
    try:
        app_data = get_application(application_id)

        candidate_text = extract_candidate_text_from_appdata(app_data)
        job_text = extract_job_text_from_appdata(app_data)

        score, rationale, strengths, gaps, remarks, outreach = llm_score_candidate(
            candidate_text, job_text
        )
        action = map_score_to_action(score)

        payload = {
            "action": action,
            "metadata": {
                "score": score,
                "rationale": rationale,
                "strengths": strengths,
                "gaps": gaps,
            },
            "note": remarks,
            "outreach_message": outreach,
        }

        # Push decision to Manatal
        post_application_action(application_id, payload)

        # Audit for observability and future learning
        log_audit(application_id, score, rationale, remarks, action, app_data)

    except Exception as e:
        # Replace with proper logging/alerting in prod
        print(f"[ERROR] processing {application_id}: {e}")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))