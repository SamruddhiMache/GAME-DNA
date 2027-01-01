def build_player_profile(mood, activities, pace, challenge, social, session, dislikes="", extra=""):
    """Convert quiz answers into a consistent, inspectable player-interest profile."""
    return {
        "current_mood": mood,
        "interest_signals": activities or [],
        "pace": pace,
        "challenge": challenge,
        "social_preference": social,
        "session_length": session,
        "dislikes": dislikes.strip(),
        "additional_interests": extra.strip(),
    }
