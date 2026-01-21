import requests
import config

def analyze_transcript(transcript):
    prompt = f"""
Extract:
1. Years of experience
2. Past companies
3. Spoken English quality (1–5)

Transcript:
{transcript}

Return JSON only.
"""

    headers = {
        "Authorization": f"Bearer {config.OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0
    }

    r = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload
    )

    return r.json()["choices"][0]["message"]["content"]
