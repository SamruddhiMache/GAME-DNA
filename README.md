# Game DNA — Player Interest Understanding & Game Concept Engine

Game DNA explores a simple question: can an AI system understand the kinds of experiences a
player enjoys, rather than asking only for a favourite game genre?

## What it does
1. Collects player preferences through a short quiz.
2. Converts answers into a structured player profile.
3. Uses Gemini to generate three tailored game concepts.
4. Offers baseline and improved prompt modes for comparison.
5. Collects star ratings and written feedback.

## Architecture
- `app.py`: Streamlit interface and user flow
- `engine/profile.py`: deterministic profile construction
- `engine/prompts.py`: baseline and improved prompt templates
- `engine/llm.py`: Gemini API integration
- `evaluation/metrics.py`: transparent heuristic rubric
- `evaluation/run_comparison.py`: same-profile prompt comparison

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Add your Gemini API key to `.env`, then run:
```bash
streamlit run app.py
```

## Evaluation plan
Use exactly the same player profiles for baseline and improved prompts. Compare:
- preference relevance,
- avoidance of stated dislikes,
- output completeness,
- specificity of the personalization rationale.

Then ask real testers to rate relevance, originality and likelihood of playing each concept
on a 1–5 scale. Report the number of testers and the actual averages. Do not present
illustrative or heuristic scores as user-study results.

## Limitations
- This MVP generates game concepts, not fully playable games.
- The heuristic rubric is not a validated creativity metric.
- User feedback is downloaded locally; persistent multi-user storage is not implemented.
- LLM outputs can vary between runs, so use repeated trials if making performance claims.

## Next improvements
- Save feedback in SQLite with consent.
- Add a preference update flow based on user ratings.
- Add duplicate/concept-diversity checks.
- Build a small playable prototype for one generated concept.
