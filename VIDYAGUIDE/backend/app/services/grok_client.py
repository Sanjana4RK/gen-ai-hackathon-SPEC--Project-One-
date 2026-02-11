"""
AI Client for VidyaGuide - Uses Groq API (100% FREE)
Get free key at: https://console.groq.com
"""

import os
import json
import pathlib
from openai import OpenAI
from dotenv import load_dotenv

_root = pathlib.Path(__file__).parent.parent.parent.parent.parent
load_dotenv(dotenv_path=_root / ".env", override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_BASE_URL = "https://api.groq.com/openai/v1"
MODEL = "llama3-70b-8192"


def get_client():
    if not GROQ_API_KEY:
        raise EnvironmentError("GROQ_API_KEY not found in .env file.")
    return OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)


def chat(messages: list, system_prompt: str = "", temperature: float = 0.7, max_tokens: int = 2048) -> str:
    try:
        client = get_client()
        full_messages = []
        if system_prompt:
            full_messages.append({"role": "system", "content": system_prompt})
        full_messages.extend(messages)
        response = client.chat.completions.create(
            model=MODEL,
            messages=full_messages,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"⚠️ AI Error: {str(e)}"


def structured_chat(prompt: str, system_prompt: str = "", temperature: float = 0.5) -> dict:
    try:
        client = get_client()
        sys = (system_prompt or "You are a helpful assistant.") + "\nIMPORTANT: Respond with valid JSON only. No markdown, no backticks, no explanation."
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": sys},
                {"role": "user", "content": prompt}
            ],
            temperature=temperature,
            max_tokens=2048,
        )
        text = response.choices[0].message.content.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        return json.loads(text)
    except json.JSONDecodeError:
        return {"error": "Failed to parse response"}
    except Exception as e:
        return {"error": str(e)}
