import requests
from config import POWER_AUTOMATE_FLOW_URL


def trigger_email_flow(email: str, assessment_link: str):
    payload = {
        "email": email,
        "assessmentLink": assessment_link
    }

    headers = {
        "Content-Type": "application/json"
    }

    response = requests.post(
        POWER_AUTOMATE_FLOW_URL,
        json=payload,
        headers=headers,
        timeout=30
    )

    return response.status_code, response.text
