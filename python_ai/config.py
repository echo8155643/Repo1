import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

def get_api_key():
    key = os.getenv("DEEPSEEK_API_KEY")
    if not key:
        raise ValueError("未在 .env 中找到 DEEPSEEK_API_KEY")
    return key