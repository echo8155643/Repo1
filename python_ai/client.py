from openai import OpenAI
from config import get_api_key

def create_client():
    return OpenAI(
        api_key=get_api_key(),
        base_url="https://api.deepseek.com"
    )