# app/scoring.py
"""
LLM-based scoring & remarks generation.
Returns:
- score (0-100)
- rationale (string, bullet-ish)
- strengths (list[str])
- gaps (list[str])
- remarks (string)
- outreach (string)
"""

import json
import os
from typing import Tuple, List

import openai
openai.api_key = os.environ.get("OPENAI_API_KEY")

SYSTEM = "You are a senior hiring officer. Be concise, professional, unbiased."
TEMPLATE = """Given the job description and candidate text, return STRICT JSON:

{{
  "score": <integer 0-100>,
  "rationale": "<2-4 bullets joined by ' • '>",
  "strengths": ["<up to 3>"],
  "gaps": ["<up to 3>"],
  "remarks": "<1-2 sentence professional note recruiters would add>",
  "outreach": "<1-2 sentence candidate-facing message (invite if strong; polite holding message if weak)>"
}}

Job Description:
{job}

Candidate:
{cand}
"""

def llm_score_candidate(candidate_text: str, job_text: str) -> Tuple[int, str, List[str], List[str], str, str]:
    prompt = TEMPLATE.format(job=job_text or "(missing)", cand=candidate_text or "(missing)")
    try:
        resp = openai.ChatCompletion.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
            messages=[
                {"role": "system", "content": SYSTEM},
                {"role": "user", "content": prompt},
            ],
            temperature=0.0,
            max_tokens=700,
        )
        raw = resp.choices[0].message.content.strip()
        data = json.loads(raw)

        score = int(data.get("score", 0))
        rationale = data.get("rationale", "")
        strengths = data.get("strengths", []) or []
        gaps = data.get("gaps", []) or []
        remarks = data.get("remarks", "")
        outreach = data.get("outreach", "")
        return score, rationale, strengths, gaps, remarks, outreach
    except Exception:
        # Safe fallback
        return (
            50,
            "LLM parsing failed; defaulting to manual review.",
            [],
            [],
            "Flagged for manual review due to parsing issue.",
            "Thank you for your application — our team will review and follow up.",
        )

def map_score_to_action(score: float) -> str:
    if score >= 80:
        return "invite_for_interview"
    if score >= 50:
        return "manual_review"
    return "decline"