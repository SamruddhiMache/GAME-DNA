# Game DNA – Project Documentation

## 1. Introduction

Game DNA is an AI-powered personalised game concept generation system that explores how generative AI can create game ideas based on individual player preferences.

Traditional game concept generators generally depend on broad text prompts. Game DNA takes a more structured approach by first collecting information about the player's interests, preferred gameplay experience and constraints.

This information is converted into a structured player profile, which is then passed to Google's Gemini API to generate personalised game concepts.

The current implementation focuses on preference profiling, prompt-based generation, user feedback collection and basic heuristic evaluation.

## 2. Problem Statement

Players have different preferences when it comes to gaming.

Some enjoy exploration and storytelling, while others prefer competitive gameplay, strategic challenges or relaxing experiences. Factors such as available time, difficulty preference and disliked gameplay elements also influence the gaming experience.

A generic game idea generator may fail to account for these differences.

**Problem:** How can generative AI be used to produce game concepts that are more relevant to an individual's gaming preferences rather than generating generic ideas?

## 3. Proposed Solution

Game DNA addresses this problem through a preference-aware generation pipeline.

The system:

1. Collects player preferences through an interactive questionnaire.
2. Converts the responses into a structured player profile.
3. Selects a prompt strategy.
4. Sends the profile and prompt to the Gemini API.
5. Receives structured game concepts in JSON format.
6. Displays the generated concepts to the player.
7. Collects feedback through ratings and comments.

The system currently generates three concepts for each request.

## 4. System Modules

### 4.1 Player Preference Profiling

**File:** `engine/profile.py`

This module converts questionnaire responses into a structured Python dictionary.

The profile contains:

| Attribute | Description |
|---|---|
| Current mood | Desired gaming experience |
| Interest signals | Activities the player enjoys |
| Pace | Preferred gameplay speed |
| Challenge | Desired difficulty |
| Social preference | Solo, cooperative or competitive |
| Session length | Available gaming time |
| Dislikes | Gameplay elements the player wants to avoid |
| Additional interests | Optional player-provided preferences |

The `build_player_profile()` function receives these values and returns a consistent dictionary.

Example:

```python
profile = {
    "current_mood": "Curious and exploratory",
    "interest_signals": [
        "Exploring unknown places",
        "Solving mysteries"
    ],
    "pace": "Slow and thoughtful",
    "challenge": "Easy",
    "social_preference": "Solo",
    "session_length": "5–10 min",
    "dislikes": "Repetitive missions",
    "additional_interests": "Unusual worlds"
}
```

This profile acts as the input for the generation process.

### 4.2 Prompt Engineering

**File:** `engine/prompts.py`

Prompt engineering is an important part of Game DNA because the quality and structure of the instructions influence the generated concepts.

The project contains two prompt strategies.

**A. Baseline Prompt**

The baseline prompt provides a simple instruction to generate three game ideas from the player profile.

It requests basic information such as:
- Title
- Hook
- Premise
- Core gameplay loop
- Tags

**B. Improved Prompt**

The improved prompt introduces more detailed game-design instructions.

It asks the model to:
- Use the player's stated interests.
- Respect preferred pace and difficulty.
- Consider social preferences and session duration.
- Avoid explicitly mentioned dislikes.
- Generate concepts with different central gameplay mechanics.
- Explain why each concept matches the player.
- Identify one potential design risk for each concept.

The improved prompt also requests a consistent JSON structure.

This makes the generated results easier to display and inspect programmatically.

### 4.3 Gemini API Integration

**File:** `engine/llm.py`

This module connects the application to Google's Gemini API using the Google Gen AI SDK.

The `generate_concepts()` function performs the following operations:

1. Retrieves the Gemini API key from environment variables.
2. Creates a Gemini API client.
3. Selects either the baseline or improved prompt.
4. Converts the player profile into JSON text.
5. Inserts the profile into the selected prompt.
6. Sends the request to the configured Gemini model.
7. Requests a JSON-formatted response.
8. Parses the returned JSON.
9. Checks that the response contains a non-empty concepts list.
10. Returns up to three concepts.

The application uses environment variables for API configuration:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_configured_model
```

The actual API key is stored locally in `.env` and should never be committed to GitHub.

### 4.4 User Interface

**File:** `app.py`

The frontend is implemented using Streamlit.

The application provides:

- A player preference questionnaire in the sidebar.
- A summary of the generated player profile.
- A selection between baseline and improved prompts.
- A button to generate game concepts.
- A display area for the generated concepts.
- Star ratings and written feedback.
- A JSON feedback export option.

Streamlit session state is used to retain generated concepts and feedback during the active application session.

### 4.5 Feedback Collection

The application collects feedback for individual generated concepts.

For each concept, the user can:
- Provide a star rating.
- Enter a written comment.

The collected information is stored in Streamlit session state and can be exported as a JSON file.

At present, feedback is not stored in a permanent database and does not automatically update the player's profile or future recommendations.

### 4.6 Heuristic Evaluation

**File:** `evaluation/metrics.py`

The evaluation module contains a custom function named `score_concept()`.

It evaluates four aspects:

| Metric | Purpose |
|---|---|
| Preference keyword match | Checks whether profile interests appear in the generated content |
| Dislike avoidance | Checks for simple keyword overlap with disliked elements |
| Output completeness | Checks whether important concept fields are present |
| Rationale specificity | Estimates the detail in the personalisation explanation |

Each metric produces a score on a 0–5 scale.

These are lightweight heuristic measures. They do not establish semantic correctness or objectively measure creativity.

Human assessment is therefore important when interpreting the generated results.

## 5. End-to-End Workflow

The current system follows this sequence:

```text
User opens Game DNA
        |
        v
Completes preference questionnaire
        |
        v
Player profile is constructed
        |
        v
Selects baseline or improved prompt
        |
        v
Profile is inserted into prompt
        |
        v
Request is sent to Gemini API
        |
        v
Gemini returns JSON response
        |
        v
Application parses the response
        |
        v
Three game concepts are displayed
        |
        v
User provides ratings/comments
        |
        v
Feedback can be exported as JSON
```

## 6. Technology Stack

- **Python:** Main programming language.
- **Streamlit:** Interactive web application.
- **Google Gemini API:** Game concept generation.
- **Google Gen AI SDK:** Communication with the Gemini model.
- **JSON:** Structured profile and model response representation.
- **python-dotenv:** Loading environment variables.
- **Git and GitHub:** Version control and project hosting.

## 7. Initial Experiments and Observations

Initial exploratory tests were conducted using three different player profiles.

### Experiment 1: Exploration and Story-Oriented Player

The profile preferred:
- Exploration
- Mystery
- Puzzles
- Story-driven experiences
- Short gaming sessions

The generated concepts included environmental exploration, timeline deduction and light-based puzzle mechanics.

### Experiment 2: Fast-Paced Competitive Player

The profile preferred:
- Fast gameplay
- Difficult challenges
- Competitive experiences
- Exploration and mystery

The generated concepts included competitive maze navigation, timed hacking challenges and racing through mysterious environments.

### Experiment 3: Relaxed Solo Player

The profile preferred:
- Slow and thoughtful gameplay
- Easy challenges
- Solo experiences
- Exploration and mystery

The profile also included negative preferences against creativity and building activities.

The generated concepts focused on environmental puzzles, audio-based investigation and relaxed exploration.

### Initial Observation

Across these exploratory tests, changing the player profile was associated with changes in the generated gameplay mechanics, themes and session designs.

The results provide preliminary evidence that the generation process responds to different player profiles.

However, these tests do not establish statistical significance or prove that the improved prompt consistently outperforms the baseline prompt.

## 8. Current Limitations

The current implementation is a working prototype and has several limitations:

1. **Basic profiling:** Player preferences are represented as questionnaire responses without weighted preference modelling.
2. **No game catalogue:** The system does not yet retrieve existing games from an external catalogue.
3. **No persistent user storage:** Feedback is available for export but is not stored in a database.
4. **No adaptive learning:** Feedback does not automatically modify future player profiles.
5. **Basic evaluation:** Keyword-based heuristics cannot fully evaluate semantic preference alignment.
6. **Limited response validation:** The Gemini response is checked for a non-empty concepts list, but strict field-level schema validation is not implemented.
7. **API dependency:** Concept generation requires a valid Gemini API key and an available API service.

## 9. Future Scope

The next development phase aims to extend Game DNA beyond concept generation.

Planned enhancements include:

- Integration with the RAWG API to retrieve existing games.
- Development of a content-based game recommendation engine.
- Weighted player preference modelling.
- Feedback-driven player profile updates.
- Persistent storage using SQLite.
- Improved API error handling and response validation.
- More systematic evaluation using recommendation and generation metrics.
- Public deployment for demonstration.

## 10. Conclusion

Game DNA demonstrates a structured approach to personalised game concept generation using generative AI.

By combining player preference profiling, prompt engineering, structured model responses and feedback collection, the project explores how AI-generated content can become more relevant to individual users.

The current prototype establishes the foundation for a broader personalised gaming platform that aims to combine original game concept generation with the discovery of existing games.

---

**Project:** Game DNA  
**Author:** Samruddhi Mache  
**Department:** Information Technology  
**Institute:** Vishwakarma Institute of Technology, Pune