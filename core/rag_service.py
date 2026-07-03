import json
import os


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

POLICY_DIR = os.path.join(BASE_DIR, "data", "policies")


def load_country_policy(country_code: str):

    filename = f"{country_code.lower()}_policy.json"

    filepath = os.path.join(POLICY_DIR, filename)

    if not os.path.exists(filepath):
        return {
            "error": "Policy file not found"
        }

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            return json.load(file)

    except Exception as e:
        return {
            "error": str(e)
        }