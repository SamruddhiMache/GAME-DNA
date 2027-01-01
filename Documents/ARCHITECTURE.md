# Game DNA – System Architecture

## 1. Overview

Game DNA follows a modular architecture in which the user interface, player profiling, prompt management, AI integration and evaluation logic are separated into different components.

The application uses Streamlit for the frontend and Google's Gemini API for game concept generation.

The architecture is designed to keep individual responsibilities separate, making the application easier to understand, test and extend.

## 2. High-Level Architecture

```text
                 USER
                  |
                  v
        +--------------------+
        |  Streamlit UI      |
        |      app.py        |
        +--------------------+
                  |
                  v
        +--------------------+
        | Player Profile     |
        |    profile.py      |
        +--------------------+
                  |
                  v
        +--------------------+
        | Prompt Management  |
        |    prompts.py      |
        +--------------------+
                  |
                  v
        +--------------------+
        | Gemini Integration |
        |      llm.py        |
        +--------------------+
                  |
                  v
        +--------------------+
        | Google Gemini API  |
        +--------------------+
                  |
                  v
        +--------------------+
        | JSON Response      |
        | Parsing and Checks |
        +--------------------+
                  |
                  v
        +--------------------+
        | Generated Concepts|
        +--------------------+
                  |
          +-------+-------+
          |               |
          v               v
   User Feedback    Heuristic
   and JSON Export  Evaluation
```

## 3. Component Responsibilities

### 3.1 Presentation Layer – `app.py`

The presentation layer handles user interaction through Streamlit.

Responsibilities:
- Display the player questionnaire.
- Collect player preferences.
- Display the constructed player profile.
- Allow prompt strategy selection.
- Trigger game concept generation.
- Display generated concepts.
- Collect ratings and comments.
- Provide feedback JSON export.

It coordinates the other modules but does not contain the main prompt definitions or profile-building logic.

### 3.2 Player Profiling Layer – `engine/profile.py`

This layer converts raw questionnaire responses into a structured player profile.

The profile is represented as a Python dictionary.

The structured representation makes it easier to pass player preferences to the prompt-generation layer.

### 3.3 Prompt Management Layer – `engine/prompts.py`

This layer stores the prompt templates used by the application.

It provides two alternatives:

- `BASELINE_PROMPT`
- `IMPROVED_PROMPT`

Keeping prompt templates separate from the API integration allows prompt instructions to be modified without changing the Gemini client implementation.

### 3.4 AI Integration Layer – `engine/llm.py`

This layer manages communication with Google's Gemini API.

Its responsibilities include:

1. Reading API configuration from environment variables.
2. Initialising the Gemini client.
3. Selecting the appropriate prompt.
4. Inserting the player profile into the prompt.
5. Sending the generation request.
6. Requesting JSON-formatted output.
7. Parsing the response.
8. Performing basic response checks.

This layer returns the generated concepts to the application.

### 3.5 Evaluation Layer – `evaluation/metrics.py`

This layer contains the custom heuristic evaluation function.

It examines generated concept text and checks:
- Preference keyword matching.
- Dislike avoidance.
- Required field completeness.
- Personalisation rationale specificity.

The evaluation function is separate from generation so that the scoring approach can be improved independently.

### 3.6 Experimentation Layer – `evaluation/run_comparison.py`

This file is part of the evaluation and experimentation area.

Its role is to support prompt comparison experiments. The exact execution flow and implemented capabilities should be documented separately after reviewing its current code.

## 4. Data Flow

The application follows this data flow:

**Step 1 – Preference Collection**

The user answers questions about their preferred gameplay experience, interests, difficulty, pace, social preferences and session duration.

**Step 2 – Profile Construction**

The `build_player_profile()` function converts the answers into a structured dictionary.

**Step 3 – Prompt Selection**

The user chooses between the baseline and improved prompt.

**Step 4 – Prompt Preparation**

The selected prompt is combined with the structured player profile.

**Step 5 – AI Request**

The prepared prompt is sent to the configured Gemini model using the Google Gen AI SDK.

**Step 6 – Response Processing**

The application reads the model response, parses its JSON content and checks for a non-empty concepts list.

**Step 7 – Concept Display**

The concepts are displayed in the Streamlit interface with their gameplay details and personalisation explanations.

**Step 8 – Feedback Collection**

The user can rate concepts and provide comments. Feedback can be exported as a JSON file.

## 5. Configuration and Environment

The project uses environment variables for API configuration.

| Variable | Purpose |
|---|---|
| `GEMINI_API_KEY` | Authenticates requests to the Gemini API |
| `GEMINI_MODEL` | Specifies the Gemini model used for generation |

The `.env` file is loaded by the application using `python-dotenv`.

The `.env.example` file provides a safe configuration template without exposing the actual API key.

## 6. Error Handling

The current implementation includes basic checks:

- Stops generation if the API key is missing.
- Detects an empty model response.
- Parses the returned JSON.
- Checks whether the response contains a non-empty concepts list.
- Displays generation errors in the Streamlit interface.

More comprehensive API error handling, retry mechanisms and strict response-schema validation are planned improvements.

## 7. Design Decisions

### Modular Separation

Each major responsibility is placed in a separate Python module. This reduces unnecessary coupling and makes individual components easier to maintain.

### Structured Player Profiles

A dictionary-based profile provides a consistent way to represent player preferences and pass them to the language model.

### Prompt Separation

Prompt templates are maintained independently of API communication, allowing experimentation with different prompt strategies.

### JSON-Based Model Output

Requesting JSON makes the model response easier to parse and display through the application.

### Environment-Based API Credentials

API keys are stored outside the source code to reduce the risk of accidentally exposing credentials.

## 8. Planned Architecture Extensions

The current architecture focuses on game concept generation. Future versions aim to introduce an additional game discovery pipeline.

The proposed extension is:

```text
           PLAYER PROFILE
                 |
                 v
        +-------------------+
        | Recommendation    |
        | Engine            |
        +-------------------+
                 |
                 v
        +-------------------+
        | RAWG Game API     |
        +-------------------+
                 |
                 v
        +-------------------+
        | Game Catalogue    |
        | Cache (SQLite)    |
        +-------------------+
                 |
                 v
        +-------------------+
        | Ranked Game       |
        | Recommendations   |
        +-------------------+
```

The long-term system will combine two capabilities:

1. **Game Discovery:** Recommend existing games using player preferences and game catalogue information.
2. **Game Creation:** Generate original game concepts using the Gemini API.

These extensions are planned and are not part of the current implemented architecture.

## 9. Conclusion

The current Game DNA architecture separates user interaction, profile construction, prompt management, AI integration and evaluation.

This modular design provides a foundation for improving the generation pipeline and extending the platform with game discovery, persistent feedback storage and adaptive personalisation.