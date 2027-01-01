# 🎮 Game DNA

### Discover your gaming preferences. Generate games that match your personality.

Game DNA is an AI-powered personalised game concept generation platform that uses player preferences and Google's Gemini API to create original, tailored game ideas.

Instead of generating random game concepts, Game DNA first builds a structured player profile based on the user's interests, preferred gameplay pace, difficulty, social preferences, available time and dislikes. This profile guides the AI to generate game concepts designed around the player's preferences.

---

## ✨ Key Features

### 1. Player Preference Profiling

- Interactive questionnaire to understand player interests and preferences.
- Captures preferred gameplay pace and challenge level.
- Identifies solo, cooperative and competitive preferences.
- Considers available gaming session duration.
- Records activities and gameplay elements the player dislikes.

### 2. AI-Powered Game Concept Generation

- Integrates Google's Gemini API.
- Generates three game concepts based on the player's profile.
- Uses structured JSON responses.
- Provides a concept title, premise, gameplay loop and distinctive mechanic.
- Explains why each concept matches the player's preferences.
- Includes session design and potential design risks.

### 3. Prompt Engineering and Experimentation

Game DNA includes two prompt strategies:

- **Baseline Prompt:** A simple prompt for generating game concepts.
- **Improved Prompt:** A structured prompt with personalisation, gameplay constraints, concept diversity and design-risk instructions.

Users can switch between both approaches to examine their outputs.

### 4. User Feedback

- Collects star ratings for generated concepts.
- Allows users to provide written comments.
- Exports collected feedback as JSON.

### 5. Basic AI Output Evaluation

Uses a transparent heuristic evaluation rubric to assess:

- Preference keyword matching.
- Dislike avoidance.
- Output completeness.
- Personalisation rationale specificity.

These heuristic scores are development aids, not validated measures of creativity or recommendation quality.

---

## 🧠 What Makes Game DNA Different?

Many basic LLM-based game generators produce ideas from a single text prompt.

Game DNA introduces a structured personalisation process:

1. Collect player preferences.
2. Convert questionnaire responses into a structured player profile.
3. Use profile information to guide AI generation.
4. Generate multiple game concepts with distinct gameplay mechanics.
5. Explain the relationship between each concept and the player's preferences.
6. Collect feedback for future personalisation improvements.

The focus is not just on generating creative ideas, but on making the generation process preference-aware and explainable.

---

## 🏗️ Current System Architecture

```text
          PLAYER INPUT
               |
               v
      Preference Questionnaire
               |
               v
       Player Profile Builder
          (profile.py)
               |
               v
         Prompt Selection
          (prompts.py)
               |
               v
          Gemini API
            (llm.py)
               |
               v
       Structured JSON Output
               |
               v
       Generated Game Concepts
               |
          +----+----+
          |         |
          v         v
      User       Heuristic
     Feedback    Evaluation
          |
          v
     JSON Export
```

---

## 🛠️ Technology Stack

| Component              | Technology                      |
| ---------------------- | ------------------------------- |
| Programming Language   | Python                          |
| Frontend               | Streamlit                       |
| Generative AI          | Google Gemini API               |
| AI Integration         | Google Gen AI SDK               |
| Data Processing        | Python, JSON                    |
| Environment Management | Python dotenv                   |
| Evaluation             | Custom Python heuristic metrics |
| Version Control        | Git and GitHub                  |

---

## 📂 Project Structure

```text
GAME-DNA/
│
├── app.py
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
├── engine/
│   ├── profile.py
│   ├── prompts.py
│   └── llm.py
│
└── evaluation/
    ├── metrics.py
    └── run_comparison.py
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or later (use a version supported by the installed dependencies).
- A Google Gemini API key.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/SamruddhiMache/GAME-DNA.git
cd GAME-DNA
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a copy of `.env.example` and name it `.env`.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Obtain an API key through Google AI Studio.

**Important:** Never commit your actual `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🧪 Evaluation Approach

The current project includes two prompt strategies that can be tested using identical player profiles.

Initial exploratory experiments examined three different player preference profiles:

- Exploration and story-oriented player.
- Fast-paced, difficult and competitive player.
- Slow-paced, easy and solo-oriented player with negative preferences.

The generated concepts were manually reviewed for preference alignment, gameplay clarity, originality, diversity and constraint satisfaction.

The initial observations suggest that changing the player profile influences the themes, mechanics and session design of generated concepts.

These experiments are preliminary. They do not yet establish a statistically validated improvement over the baseline prompt.

---

## 🛣️ Future Roadmap

The following enhancements are planned:

- [ ] Integrate the RAWG game catalogue API.
- [ ] Build a content-based game recommendation engine.
- [ ] Introduce weighted player preferences.
- [ ] Implement feedback-driven profile adaptation.
- [ ] Add persistent storage for user preferences and feedback.
- [ ] Introduce semantic similarity-based evaluation.
- [ ] Develop a comprehensive recommendation evaluation framework.
- [ ] Deploy the application for public demonstration.

---

## 🔐 API Key and Security

Game DNA uses environment variables to manage API credentials.

- `.env` stores local API credentials and is excluded from Git.
- `.env.example` provides a template for environment configuration.
- Users must provide their own Gemini API key to run the application.

---

## 👩‍💻 Author

**Samruddhi Mache**

B.Tech – Information Technology
Vishwakarma Institute of Technology, Pune

GitHub: [SamruddhiMache](https://github.com/SamruddhiMache)

---

*Game DNA is an evolving project exploring the intersection of generative AI, player preference modelling and personalised game experiences.*
