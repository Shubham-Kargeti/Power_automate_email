import os
from dotenv import load_dotenv

load_dotenv()

POWER_AUTOMATE_FLOW_URL = os.getenv("POWER_AUTOMATE_FLOW_URL")

if not POWER_AUTOMATE_FLOW_URL:
    raise ValueError("POWER_AUTOMATE_FLOW_URL is not set in .env file")
