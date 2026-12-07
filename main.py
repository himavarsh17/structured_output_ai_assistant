"""CLI entry point for the Structured Output AI Assistant."""
import argparse
import json
from classifier import classify_message
from validator import validate_response, ValidationError

def main():
    parser = argparse.ArgumentParser(description="Student Service Desk message router (offline simulation).")
    parser.add_argument("message", nargs="?", help="Student message to classify")
    parser.add_argument("--prompt", choices=["v1", "v2"], default="v2", help="Prompt version")
    args = parser.parse_args()

    message = args.message
    if message is None:
        message = input("Enter a student service message: ")

    raw_response = classify_message(message, prompt_version=args.prompt)
    try:
        result = validate_response(raw_response)
        print(json.dumps(result, indent=2))
    except ValidationError as exc:
        print(json.dumps({"error": str(exc), "status": "validation_failed"}, indent=2))

if __name__ == "__main__":
    main()
