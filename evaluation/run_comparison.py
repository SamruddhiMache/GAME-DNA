"""
Run this after setting GEMINI_API_KEY.
It generates baseline and improved concepts for the same sample profiles.
It does NOT claim one is better automatically; inspect and score outputs.
"""
import json
from engine.llm import generate_concepts

SAMPLE_PROFILE = {
    "current_mood": "Curious and exploratory",
    "interest_signals": ["Exploring unknown places", "Solving mysteries", "Collecting and discovering"],
    "pace": "Slow and thoughtful",
    "challenge": "Moderate",
    "social_preference": "Solo",
    "session_length": "10-20 min",
    "dislikes": "Repetitive missions and long unskippable dialogue",
    "additional_interests": "Abandoned places and unusual clues"
}

baseline = generate_concepts(SAMPLE_PROFILE, improved=False)
improved = generate_concepts(SAMPLE_PROFILE, improved=True)

with open("evaluation/comparison_output.json", "w", encoding="utf-8") as f:
    json.dump({
        "profile": SAMPLE_PROFILE,
        "baseline": baseline,
        "improved": improved
    }, f, indent=2, ensure_ascii=False)

print("Saved evaluation/comparison_output.json")
print("Review both outputs with the same rubric and collect human ratings.")
