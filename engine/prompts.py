import json

BASELINE_PROMPT = """
Create three creative game ideas for this player:
{profile}

Return JSON with a top-level key "concepts". Each concept must have:
title, hook, premise, core_loop, tags.
"""

IMPROVED_PROMPT = """
You are a thoughtful game concept designer. Create exactly three distinct, feasible game
concepts for the player profile below.

PLAYER PROFILE:
{profile}

DESIGN RULES:
1. Use the player's stated interests as evidence; do not invent personal traits.
2. Explain specifically why each concept fits the profile.
3. Respect the preferred pace, challenge, social preference and session length.
4. Avoid the dislikes the player mentioned.
5. Make the three concepts meaningfully different in their central mechanic, not just
   different settings or names.
6. Avoid generic concepts such as "save the world" unless there is a distinctive mechanic.
7. Keep each concept concise enough to understand quickly.
8. Include one design risk or uncertainty for each concept rather than pretending it is perfect.

Return valid JSON only, with this exact shape:
{
  "concepts": [
    {
      "title": "short memorable title",
      "hook": "one-sentence pitch",
      "premise": "2-3 sentences",
      "core_loop": "what the player repeatedly does",
      "distinctive_mechanic": "what makes the gameplay different",
      "personalization_rationale": "connect the idea to actual profile signals",
      "session_design": "how a typical session fits the available time",
      "design_risk": "one possible weakness to test",
      "tags": ["tag1", "tag2"]
    }
  ]
}
"""
