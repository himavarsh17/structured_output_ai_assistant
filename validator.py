"""Strict validation for the assistant's JSON-shaped response."""
import json
from prompts import ALLOWED_CATEGORIES

class ValidationError(ValueError):
    """Raised when a response does not meet the output contract."""

REQUIRED_KEYS = {"category", "priority", "response", "confidence"}
ALLOWED_PRIORITIES = {"low", "medium", "high"}

def validate_response(raw):
    """Accept a JSON string or dict and return a validated dict."""
    if raw is None or raw == "":
        raise ValidationError("Empty response.")
    if isinstance(raw, str):
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise ValidationError(f"Malformed JSON: {exc.msg}") from exc
    elif isinstance(raw, dict):
        data = raw
    else:
        raise ValidationError("Response must be a JSON string or object.")

    if not isinstance(data, dict):
        raise ValidationError("Top-level JSON value must be an object.")
    if set(data.keys()) != REQUIRED_KEYS:
        missing = sorted(REQUIRED_KEYS - set(data.keys()))
        extra = sorted(set(data.keys()) - REQUIRED_KEYS)
        raise ValidationError(f"Incorrect keys. Missing: {missing}; extra: {extra}")
    if data["category"] not in ALLOWED_CATEGORIES:
        raise ValidationError(f"Invalid category: {data['category']!r}")
    if data["priority"] not in ALLOWED_PRIORITIES:
        raise ValidationError("Priority must be low, medium, or high.")
    if not isinstance(data["response"], str) or not data["response"].strip():
        raise ValidationError("Response text must not be empty.")
    if isinstance(data["confidence"], bool) or not isinstance(data["confidence"], (int, float)):
        raise ValidationError("Confidence must be numeric.")
    if not 0 <= data["confidence"] <= 1:
        raise ValidationError("Confidence must be between 0 and 1.")
    return data
