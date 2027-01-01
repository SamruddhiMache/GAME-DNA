# Game DNA – Future Development Roadmap

## 1. Vision

The long-term vision of Game DNA is to build a personalised gaming platform that understands player preferences and uses them for both game discovery and original game concept generation.

The platform aims to answer two questions:

1. Which existing games would this player enjoy?
2. What kind of original game concepts could be designed around this player's preferences?

The current prototype establishes the foundation through player profiling, Gemini-powered concept generation, prompt experimentation and feedback collection.

The following roadmap describes the planned development phases.

## 2. Phase 1 – Improve Player Preference Modelling

**Objective:** Move beyond basic questionnaire responses towards a more expressive player profile.

Planned enhancements:

- Introduce weighted preferences.
- Separate positive preferences from negative preferences.
- Identify important gameplay constraints.
- Represent interests and gameplay styles more consistently.
- Allow users to update their preferences.

**Expected outcome:** A richer player profile that can support both game recommendations and concept generation.

## 3. Phase 2 – Existing Game Catalogue Integration

**Objective:** Introduce real games into the platform instead of relying only on AI-generated concepts.

### Proposed Integration: RAWG API

RAWG is being considered as an external video game catalogue source.

Potential information includes:

- Game titles and descriptions.
- Genres and tags.
- Release dates.
- Platforms.
- Ratings and other available metadata.
- Game images and store information where available.

Planned implementation:

1. Obtain API access.
2. Create a separate catalogue integration module.
3. Retrieve game information from the API.
4. Normalise the retrieved game metadata.
5. Store suitable catalogue records in SQLite.
6. Handle API errors, rate limits and cache availability.

**Expected outcome:** Access to a structured catalogue of existing games.

## 4. Phase 3 – Content-Based Game Recommendation Engine

**Objective:** Recommend existing games based on the player's profile.

The proposed recommendation pipeline is:

```text
       PLAYER PROFILE
              |
              v
      Preference Extraction
              |
              v
       Game Catalogue
              |
              v
      Feature Comparison
              |
              v
       Relevance Scoring
              |
              v
       Ranked Game List
              |
              v
      Personalised Results
```

Potential recommendation signals:

- Genre and gameplay tags.
- Preferred activities.
- Game description similarity.
- Difficulty and gameplay characteristics where reliable metadata is available.
- Platform preferences.
- Explicit positive and negative preferences.

The initial version will focus on content-based ranking because it does not require a large dataset of user interactions.

**Expected outcome:** A ranked list of existing games with explanations of why each game matches the player.

## 5. Phase 4 – Feedback-Driven Personalisation

**Objective:** Use player feedback to improve future experiences.

Planned feedback actions:

- Like a recommendation.
- Dislike a recommendation.
- Save a game to favourites.
- Skip a recommendation.
- Rate a generated game concept.
- Provide written feedback.

Planned enhancements:

- Store feedback persistently.
- Identify recurring positive and negative preference signals.
- Update the player profile based on explicit feedback.
- Use the updated profile in subsequent recommendations and generation requests.

**Expected outcome:** A system that can gradually adapt to a player's expressed preferences.

This will be a controlled profile-update mechanism, not an assumption that one rating completely represents a player's interests.

## 6. Phase 5 – Improved AI Generation

**Objective:** Improve the reliability, diversity and quality of generated game concepts.

Planned enhancements:

- Strict JSON schema validation.
- Better handling of malformed model responses.
- API error handling and retry mechanisms.
- More diverse prompt strategies.
- Improved negative-preference handling.
- More systematic concept evaluation.
- Clearer explanations of personalisation decisions.

**Expected outcome:** A more reliable and maintainable generation pipeline.

## 7. Phase 6 – Advanced Recommendation and Evaluation

**Objective:** Improve recommendation quality and measure system performance more systematically.

Potential enhancements:

### Semantic Similarity

Explore text embeddings to compare player interests with game descriptions and tags.

### Recommendation Metrics

- Precision@K.
- Recall@K.
- NDCG@K.
- Catalogue coverage.
- Recommendation diversity.

These metrics will be introduced when suitable relevance judgements or interaction data are available.

### Generation Metrics

- Preference alignment.
- Constraint satisfaction.
- Concept diversity.
- Gameplay clarity.
- Originality.
- Personalisation quality.

Human assessment will remain important because automated metrics cannot fully capture creative quality.

## 8. Phase 7 – Deployment and User Experience

**Objective:** Make Game DNA accessible beyond the local development environment.

Planned enhancements:

- Deploy the Streamlit application.
- Configure API credentials securely through hosting secrets.
- Improve loading and error states.
- Add persistent user data storage.
- Improve the visual presentation of recommendations.
- Add screenshots and a live demonstration link to the repository.

## 9. Long-Term Vision

The proposed platform will bring together two connected systems:

### Game Discovery

Find existing games that match a player's interests and gameplay preferences.

### Game Creation

Generate original game concepts based on the same player profile.

Both systems will use a shared preference model, allowing the platform to provide a more consistent personalised experience.

## 10. Development Priority

| Priority | Enhancement | Status |
|---|---|---|
| 1 | Player profiling and concept generation | Implemented |
| 2 | Prompt experimentation and feedback collection | Initial implementation |
| 3 | Improved evaluation framework | Planned |
| 4 | RAWG catalogue integration | Planned |
| 5 | Content-based recommendation engine | Planned |
| 6 | Persistent feedback and profile adaptation | Planned |
| 7 | Advanced semantic recommendation | Planned |
| 8 | Public deployment | Planned |

## 11. Conclusion

Game DNA is being developed incrementally, starting with a working AI-powered game concept generation prototype.

The next major milestone is to introduce existing game discovery through an external catalogue and build a recommendation engine around the same player profile.

The long-term goal is to create a unified personalised gaming experience that combines AI-generated ideas, existing game recommendations and feedback-driven personalisation.