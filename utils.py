# app/utils.py
"""
Utility helpers:
- clean_text: normalize whitespace
- extract_candidate_text_from_appdata / extract_job_text_from_appdata
- log_audit: append JSONL audit entries
- safe_get: nested dict getter
"""

import io
import json
import os
from datetime import datetime
from typing import Any, Dict

def clean_text(text: str) -> str:
    if not text:
        return ""
    return " ".join(str(text).replace("\r", " ").split())

def safe_get(d: Dict[str, Any], path: str, default=None):
    """
    Nested getter: safe_get(obj, "a.b.c", default)
    """
    cur = d
    for part in path.split("."):
        if not isinstance(cur, dict) or part not in cur:
            return default
        cur = cur[part]
    return cur

def extract_candidate_text_from_appdata(app_data: dict) -> str:
    # Try common fields
    for key in ("resume_text", "candidate_summary", "bio", "notes"):
        v = app_data.get(key)
        if isinstance(v, str) and v.strip():
            return clean_text(v)

    # If candidate/profile nested
    prof = app_data.get("candidate") or app_data.get("profile") or {}
    for key in ("summary", "headline", "bio"):
        v = prof.get(key)
        if isinstance(v, str) and v.strip():
            return clean_text(v)

    # Fallback
    return ""

def extract_job_text_from_appdata(app_data: dict) -> str:
    # Flat
    for key in ("job_description", "description", "position_description"):
        v = app_data.get(key)
        if isinstance(v, str) and v.strip():
            return clean_text(v)

    # Nested job object
    job = app_data.get("job") or app_data.get("position") or {}
    for key in ("description", "body", "details", "summary"):
        v = job.get(key)
        if isinstance(v, str) and v.strip():
            return clean_text(v)

    return ""

def log_audit(
    application_id: str,
    score: int,
    rationale: str,
    remarks: str,
    action: str,
    payload: dict,
    path: str | None = None,
):
    """
    Append a JSONL record for observability and future learning.
    """
    dest = path or os.environ.get("AUDIT_LOG_PATH") or "audit_logs.jsonl"
    entry = {
        "timestamp": datetime.utcnow().isoformat(timespec="seconds") + "Z",
        "application_id": application_id,
        "score": score,
        "rationale": rationale,
        "remarks": remarks,
        "action": action,
        "payload": payload,
    }
    with open(dest, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return dest