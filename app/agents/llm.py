# app/agents/llm.py

from langchain_google_genai import ChatGoogleGenerativeAI
from app import config

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-flash-lite-latest",
        api_key=config.GOOGLE_API_KEY,
        max_retries=6,
    )