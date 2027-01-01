import json
import os
from google import genai
from engine.prompts import BASELINE_PROMPT, IMPROVED_PROMPT

def _client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
    return genai.Client(api_key=api_key)

def generate_concepts(profile, improved=True):
    client = _client()
    prompt_template = IMPROVED_PROMPT if improved else BASELINE_PROMPT
    prompt = prompt_template.replace("{profile}", json.dumps(profile, ensure_ascii=False, indent=2))
    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config={"response_mime_type": "application/json"},
    )
    raw = response.text
    if not raw:
        raise RuntimeError("The model returned an empty response.")

    data = json.loads(raw)
    concepts = data.get("concepts", [])
    if not isinstance(concepts, list) or len(concepts) == 0:
        raise ValueError("The model response did not contain a valid concepts list.")
    return concepts[:3]
