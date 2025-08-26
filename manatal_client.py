# manatal_client.py
"""
Handles communication with the Manatal API for application retrieval
and automated actions (e.g., interview scheduling, rejection).

This version uses the official Manatal open API endpoint:
https://api.manatal.com/open/v3/
"""

import os
import requests

MANATAL_BASE = os.environ.get("MANATAL_BASE_URL", "https://api.manatal.com/open/v3")
MANATAL_TOKEN = os.environ.get("MANATAL_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {MANATAL_TOKEN}",
    "Content-Type": "application/json"
}

def get_application(application_id: str) -> dict:
    """
    Fetches an application by ID from Manatal.
    """
    url = f"{MANATAL_BASE}/applications/{application_id}"
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.json()

def post_application_action(application_id: str, payload: dict) -> dict:
    """
    Posts an action for an application (e.g., move to interview, reject).
    """
    url = f"{MANATAL_BASE}/applications/{application_id}/actions"
    resp = requests.post(url, json=payload, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    return resp.json()