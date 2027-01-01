import json
import streamlit as st
from dotenv import load_dotenv

from engine.profile import build_player_profile
from engine.llm import generate_concepts
from evaluation.metrics import score_concept

load_dotenv()

st.set_page_config(page_title="Game DNA", page_icon="🧬", layout="wide")

st.title("🧬 Game DNA")
st.caption("Discover what makes a game feel right for you — then generate concepts around it.")

with st.sidebar:
    st.header("Player DNA")
    mood = st.selectbox("What kind of experience do you want right now?",
                        ["Curious and exploratory", "Relaxed and calming", "Competitive and intense",
                         "Challenging and strategic", "Immersive and story-driven"])
    preferred_activities = st.multiselect(
        "Which activities sound most enjoyable?",
        ["Exploring unknown places", "Solving mysteries", "Building or creating",
         "Making strategic decisions", "Competing against others", "Collecting and discovering",
         "Following a story", "Solving puzzles"],
        default=["Exploring unknown places", "Solving mysteries"]
    )
    pace = st.radio("Preferred pace", ["Slow and thoughtful", "Balanced", "Fast-paced"], index=1)
    challenge = st.radio("How challenging should it be?", ["Easy", "Moderate", "Difficult"], index=1)
    social = st.radio("How would you prefer to play?", ["Solo", "Co-operative", "Competitive", "No preference"])
    session = st.select_slider("Typical time available", options=["5–10 min", "10–20 min", "20–40 min", "40+ min"])
    dislikes = st.text_area("What usually makes you lose interest in a game?",
                            placeholder="For example: repetitive missions, too much dialogue...")
    extra = st.text_input("Anything else you enjoy? (optional)",
                          placeholder="e.g. unusual worlds, clever twists, nature")

profile = build_player_profile(
    mood=mood,
    activities=preferred_activities,
    pace=pace,
    challenge=challenge,
    social=social,
    session=session,
    dislikes=dislikes,
    extra=extra,
)

st.subheader("Your current player profile")
cols = st.columns(3)
cols[0].metric("Preferred pace", profile["pace"])
cols[1].metric("Challenge", profile["challenge"])
cols[2].metric("Play style", profile["social_preference"])
st.write("**Interest signals:**", ", ".join(profile["interest_signals"]) or "Not specified")
st.write("**Avoid:**", profile["dislikes"] or "No specific dislikes shared")

if "concepts" not in st.session_state:
    st.session_state.concepts = None
if "feedback" not in st.session_state:
    st.session_state.feedback = {}

left, right = st.columns([1, 1])
with left:
    generation_mode = st.radio("Generation approach", ["Improved prompt", "Baseline prompt"], horizontal=True)
with right:
    st.write("")
    generate = st.button("Generate my game concepts", type="primary", use_container_width=True)

if generate:
    try:
        with st.spinner("Understanding your preferences and creating concepts..."):
            st.session_state.concepts = generate_concepts(profile, improved=(generation_mode == "Improved prompt"))
            st.session_state.last_profile = profile
            st.session_state.last_mode = generation_mode
            st.session_state.feedback = {}
    except Exception as e:
        st.error(f"Generation failed: {e}")
        st.info("Check that GEMINI_API_KEY is set in your .env file and that the API key is valid.")

if st.session_state.concepts:
    st.divider()
    st.subheader("Your generated concepts")
    for i, concept in enumerate(st.session_state.concepts, start=1):
        with st.container(border=True):
            st.markdown(f"### {i}. {concept.get('title', 'Untitled concept')}")
            st.caption(concept.get("hook", ""))
            st.write(concept.get("premise", ""))
            c1, c2, c3 = st.columns(3)
            c1.write(f"**Core loop**\n\n{concept.get('core_loop', '')}")
            c2.write(f"**Why it fits you**\n\n{concept.get('personalization_rationale', '')}")
            c3.write(f"**Session design**\n\n{concept.get('session_design', '')}")
            st.write("**Distinctive mechanic:**", concept.get("distinctive_mechanic", ""))
            st.write("**Potential risk:**", concept.get("design_risk", ""))
            st.write("**Tags:**", ", ".join(concept.get("tags", [])))
            rating = st.feedback("stars", key=f"rating_{i}")
            comment = st.text_input("What worked or did not work?", key=f"comment_{i}")
            if rating is not None:
                st.session_state.feedback[str(i)] = {
                    "title": concept.get("title"),
                    "rating": int(rating) + 1,
                    "comment": comment
                }

    if st.button("Save feedback as JSON"):
        payload = {
            "profile": st.session_state.get("last_profile", {}),
            "generation_mode": st.session_state.get("last_mode", ""),
            "feedback": st.session_state.feedback
        }
        st.download_button("Download feedback", data=json.dumps(payload, indent=2),
                           file_name="game_dna_feedback.json", mime="application/json")

st.divider()
st.subheader("How to evaluate prompt improvements")
st.write(
    "Generate concepts once with the baseline prompt and once with the improved prompt "
    "using the same player profile. Then compare the concepts with the rubric in "
    "`evaluation/metrics.py` and collect real user ratings. Do not treat generated examples "
    "as measured results."
)
