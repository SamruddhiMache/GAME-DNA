# Game DNA – Prompt Improvements and Evaluation

## 1. Objective

The objective of this evaluation is to examine whether structured prompt instructions and player preference information can help generate more relevant and varied game concepts.

The project explores two prompt strategies:

- Baseline Prompt
- Improved Prompt

The evaluation focuses on preference alignment, gameplay clarity, originality, concept diversity and satisfaction of player constraints.

## 2. Prompt Engineering Approach

### 2.1 Baseline Prompt

The baseline prompt gives the language model a simple instruction to generate three game ideas based on a player profile.

It requests the following fields:

- Title
- Hook
- Premise
- Core gameplay loop
- Tags

**Limitation:**

The baseline prompt does not provide detailed instructions about concept diversity, explaining personalisation, identifying design risks or handling negative preferences.

### 2.2 Improved Prompt

The improved prompt introduces more specific game-design instructions.

It asks Gemini to:

1. Generate exactly three distinct game concepts.
2. Use the player's stated interests as evidence.
3. Respect preferred pace and challenge level.
4. Consider social preferences and session duration.
5. Avoid explicitly mentioned dislikes.
6. Make concepts different in their central gameplay mechanics.
7. Avoid generic game ideas.
8. Explain why each concept matches the player.
9. Identify a possible design risk for each concept.
10. Return the results in a consistent JSON structure.

### 2.3 Output Structure

The improved prompt requests these fields:

| Field | Purpose |
|---|---|
| Title | Name of the game concept |
| Hook | Short description of the idea |
| Premise | Background and setting |
| Core loop | Repeated player actions |
| Distinctive mechanic | Main gameplay innovation |
| Personalisation rationale | Explanation of preference alignment |
| Session design | Expected session experience |
| Design risk | Potential weakness |
| Tags | Relevant categories |

## 3. Why Was the Prompt Improved?

The improvements were introduced to address specific limitations of basic LLM-generated game ideas.

| Baseline limitation | Improvement introduced |
|---|---|
| Generic game ideas | Instructions to avoid generic concepts |
| Weak personalisation explanation | Explicit personalisation rationale |
| Similar concepts | Requirement for different central mechanics |
| Ignored negative preferences | Explicit dislike avoidance |
| Unclear session suitability | Session design requirement |
| No discussion of weaknesses | Design risk field |
| Inconsistent output detail | Structured JSON fields |

These changes are intended to make the generation process more controlled and easier to evaluate.

## 4. Experimental Setup

Initial exploratory testing was conducted using three different player profiles.

**Model configuration:** The model was selected through the `GEMINI_MODEL` environment variable.

**Generation approach:** Improved Prompt.

**Number of concepts:** Three per profile.

**Evaluation method:** Manual review using a preliminary rating rubric.

The experiments were designed to examine how the generated concepts respond to different player preferences.

## 5. Experiment 001 – Exploration and Story-Oriented Player

### Player Profile

- Pace: Moderate
- Challenge: Medium
- Play style: Single-player
- Interests: Puzzles, story and mystery
- Session duration: 5–10 minutes

### Generated Concepts

| Concept | Main gameplay idea |
|---|---|
| Echoes of the Atoll | Explore a shifting archipelago using audio-frequency clues |
| Chronicle Cartographer | Reconstruct historical events through artifact and timeline deduction |
| Stellar Spore | Explore an alien station using light-refraction mechanics |

### Preliminary Manual Ratings

| Evaluation criterion | Rating |
|---|---:|
| Preference alignment | 5/5 |
| Gameplay clarity | 5/5 |
| Mechanic originality | 4/5 |
| Concept diversity | 4/5 |
| Constraint satisfaction | 5/5 |
| Risk identification | 5/5 |

### Observation

The concepts reflected the player's interest in exploration, puzzles and storytelling. Their proposed session durations also aligned with the short-session preference.

## 6. Experiment 002 – Fast-Paced Competitive Player

### Player Profile

- Pace: Fast-paced
- Challenge: Difficult
- Play style: Competitive
- Interests: Exploring unknown places and solving mysteries

### Generated Concepts

| Concept | Main gameplay idea |
|---|---|
| Quantum Cartographer | Race through a procedurally changing alien maze |
| Cryptic Circuit | Compete in timed hacking and deduction rounds |
| Aether Spire | Race through mysterious ruins while solving glyph puzzles |

### Preliminary Manual Ratings

| Concept | Preference alignment | Clarity | Originality | Competitive fit | Session fit |
|---|---:|---:|---:|---:|---:|
| Quantum Cartographer | 5/5 | 4/5 | 5/5 | 5/5 | 5/5 |
| Cryptic Circuit | 5/5 | 4/5 | 4/5 | 5/5 | 5/5 |
| Aether Spire | 5/5 | 4/5 | 4/5 | 4/5 | 5/5 |

### Observation

The generated concepts incorporated timed challenges, competitive mechanics and exploration-based gameplay.

The concepts differed in their central mechanics rather than relying only on different settings.

## 7. Experiment 003 – Relaxed Solo Player with Negative Preferences

### Player Profile

- Pace: Slow and thoughtful
- Challenge: Easy
- Play style: Solo
- Interests: Exploring unknown places and solving mysteries
- Dislikes: Creativity and building activities
- Session duration: 5–10 minutes

### Generated Concepts

| Concept | Main gameplay idea |
|---|---|
| Echoes of the Archive | Investigate audio logs and reconstruct forgotten memories |
| Cartographer's Quill | Examine clues and identify landmarks on historical maps |
| The Last Lantern | Redirect light through mirror puzzles to reveal hidden routes |

### Preliminary Manual Ratings

| Concept | Preference alignment | Clarity | Originality | Relaxed gameplay fit | Dislike avoidance |
|---|---:|---:|---:|---:|---:|
| Echoes of the Archive | 5/5 | 5/5 | 4/5 | 4/5 | 5/5 |
| Cartographer's Quill | 5/5 | 4/5 | 3/5 | 5/5 | 5/5 |
| The Last Lantern | 5/5 | 5/5 | 4/5 | 5/5 | 5/5 |

### Observation

The generated concepts focused on relaxed exploration, investigation and environmental puzzles.

The concepts did not rely on building or creative construction activities, which the player had explicitly excluded.

Cartographer's Quill could benefit from more interactive gameplay.

## 8. Cross-Experiment Observations

The three experiments produced noticeably different types of concepts.

| Player profile | Observed generation characteristics |
|---|---|
| Exploration and story-oriented | Narrative exploration and deduction |
| Fast-paced and competitive | Timed challenges, races and competitive mechanics |
| Relaxed solo player | Environmental puzzles and calm investigation |

### Key Findings

1. The generated gameplay themes changed with the player's stated interests.
2. Pace and challenge preferences were reflected in the proposed mechanics.
3. Session duration was considered in the generated session designs.
4. Negative preferences were addressed in the third experiment.
5. The improved prompt encouraged explanations connecting concepts to player preferences.

These observations provide preliminary evidence of profile-conditioned generation.

## 9. Limitations of the Evaluation

The current experiments have several limitations:

- Only three player profiles were tested.
- All three exploratory profiles used the improved prompt.
- A controlled baseline-versus-improved comparison has not yet been completed.
- Ratings were assigned through manual review and are not results from a formal user study.
- The sample is too small to establish general performance improvements.
- Originality and preference alignment involve subjective judgement.
- The heuristic evaluation function uses keyword matching and cannot fully understand semantic relevance.

Therefore, the results should be treated as preliminary observations rather than statistically validated findings.

## 10. Planned Evaluation Improvements

Future experiments will use a more systematic evaluation process.

### A. Controlled Prompt Comparison

Both prompt strategies will be tested using the same player profiles.

The following conditions will be kept consistent:

- Player profile
- Gemini model
- Number of generated concepts
- Evaluation criteria

Where possible, multiple generations will be collected to account for variation in model outputs.

### B. Expanded Evaluation Criteria

| Metric | Evaluation objective |
|---|---|
| Preference alignment | How well does the concept reflect player interests? |
| Constraint satisfaction | Does it respect pace, challenge and session preferences? |
| Dislike avoidance | Does it avoid explicitly unwanted elements? |
| Gameplay clarity | Can the main gameplay loop be understood? |
| Originality | Does the concept introduce an interesting mechanic? |
| Concept diversity | Are the generated concepts meaningfully different? |
| Personalisation quality | Does the explanation connect to actual profile signals? |

### C. Automated and Human Evaluation

The existing heuristic evaluation will be retained as a lightweight automated check.

Human ratings will be collected separately to assess qualities that simple keyword matching cannot reliably measure.

### D. Future Quantitative Analysis

Future experiments will compare average criterion scores between prompt strategies across multiple profiles and generations.

Results will be reported with sample sizes and appropriate limitations rather than relying on a few generated examples.

## 11. Conclusion

The initial experiments demonstrate that Game DNA can generate different types of game concepts for different player profiles using a structured improved prompt.

The prompt design introduces explicit instructions for personalisation, gameplay constraints, concept diversity and design-risk identification.

Although the early observations are encouraging, a controlled comparison between baseline and improved prompts is still required to determine whether the improved strategy provides a measurable benefit.

The evaluation framework will be expanded as the project develops.