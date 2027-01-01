def score_concept(concept, profile):
    """
    Lightweight transparent heuristic rubric (0-5 each).
    This is a development aid, not a validated measure of creativity.
    Human ratings should be reported separately.
    """
    text = " ".join([
        str(concept.get("premise", "")),
        str(concept.get("core_loop", "")),
        str(concept.get("personalization_rationale", "")),
        str(concept.get("session_design", "")),
    ]).lower()

    signals = [s.lower() for s in profile.get("interest_signals", []) if s]
    matched = sum(1 for signal in signals if any(word in text for word in signal.split()))
    relevance = min(5, round(5 * matched / max(1, len(signals)))) if signals else 2

    dislikes = profile.get("dislikes", "").lower()
    avoids_dislikes = 5 if not dislikes else (3 if not any(
        word in text for word in dislikes.split() if len(word) > 4
    ) else 1)

    has_required_fields = all(concept.get(k) for k in
        ["title", "premise", "core_loop", "distinctive_mechanic", "personalization_rationale"])
    completeness = 5 if has_required_fields else 2

    rationale = concept.get("personalization_rationale", "")
    specificity = min(5, 1 + len(rationale.split()) // 12)

    return {
        "preference_keyword_match_0_5": relevance,
        "dislike_avoidance_heuristic_0_5": avoids_dislikes,
        "output_completeness_0_5": completeness,
        "rationale_specificity_0_5": specificity,
        "note": "Heuristic scores only; validate with human ratings."
    }
