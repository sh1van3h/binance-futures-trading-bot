import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
API_SECRET = os.getenv("API_SECRET")

if not API_KEY:
    raise ValueError("API_KEY not found in .env")

if not API_SECRET:
    raise ValueError("API_SECRET not found in .env")