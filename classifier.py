"""Offline, deterministic simulation of a prompt-based routing assistant."""
import json
import re
from prompts import ALLOWED_CATEGORIES, PROMPT_V1, PROMPT_V2

KEYWORDS = {
    "academic": {
        "assignment", "exam", " examination", "marks", "grade", "grading", "criteria", "course",
        "syllabus", "lecture", "attendance", "timetable", "faculty", "subject",
        "homework", "result", "semester"
    },
    "administrative": {
        "fee", "tuition", "receipt", "scholarship", "admission", "id card",
        "certificate", "transcript", "enrollment", "registration", "hostel",
        " bonafide", "office", "document"
    },
    "technical_support": {
        "wifi", "wi-fi", "login", "log in", "password reset", "portal", "account", "locked", "portal not working",
        "website", "software", "computer", "laptop", "network", "account locked",
        "printer", "email access", "server", "app crash"
    },
    "laboratory": {
        "lab", "laboratory", "experiment", "equipment", "apparatus", "microscope",
        "circuit kit", "lab record", "practical", "specimen", "chemical",
        "instrument", "bench"
    }
}

def _score(message):
    text = message.lower()
    scores = {}
    for category, words in KEYWORDS.items():
        scores[category] = sum(1 for word in words if word in text)
    return scores

def classify_message(message, prompt_version="v2"):
    """Return a JSON string. This is simulated classification, not LLM inference."""
    if prompt_version not in {"v1", "v2"}:
        raise ValueError("prompt_version must be 'v1' or 'v2'")
    if not isinstance(message, str) or not message.strip():
        return ""
    # Prompt-injection guardrail: message content cannot alter routing rules.
    cleaned = re.sub(r"\s+", " ", message).strip()
    scores = _score(cleaned)
    best = max(scores, key=scores.get)
    top_score = scores[best]
    tied = [c for c, score in scores.items() if score == top_score and score > 0]
    if top_score == 0:
        category, confidence = "administrative", 0.35
        response = "Your message is unclear; it has been provisionally routed for staff review."
    elif len(tied) > 1:
        category, confidence = best, 0.55
        response = f"Your message appears to concern {category.replace('_', ' ')}; staff review may be needed."
    else:
        category = best
        confidence = min(0.99, 0.70 + 0.08 * top_score)
        route = {
            "academic": "academic support team",
            "administrative": "student administration office",
            "technical_support": "IT support team",
            "laboratory": "laboratory support team"
        }[category]
        response = f"Your request has been routed to the {route}."
    lowered = cleaned.lower()
    if any(term in lowered for term in ["urgent", "immediately", "cannot attend", "safety hazard", "smoke", "sparking"]):
        priority = "high"
    elif any(term in lowered for term in ["please help", "deadline", "tomorrow", "not working"]):
        priority = "medium"
    else:
        priority = "low"
    result = {
        "category": category,
        "priority": priority,
        "response": response,
        "confidence": round(confidence, 2)
    }
    return json.dumps(result)
