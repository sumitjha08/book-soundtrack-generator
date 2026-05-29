def build_query(emotion, theme):

    mapping = {

        # SADNESS

        ("sadness", "romance"):
            "heartbreak songs",

        ("sadness", "war"):
            "epic tragic soundtrack",

        ("sadness", "fantasy"):
            "emotional fantasy soundtrack",

        ("sadness", "mystery"):
            "melancholic mystery soundtrack",

        ("sadness", "horror"):
            "dark emotional soundtrack",

        # JOY

        ("joy", "romance"):
            "happy love songs",

        ("joy", "fantasy"):
            "adventure fantasy soundtrack",

        ("joy", "war"):
            "victory soundtrack",

        ("joy", "mystery"):
            "uplifting cinematic music",

        # FEAR

        ("fear", "mystery"):
            "suspense thriller soundtrack",

        ("fear", "horror"):
            "dark horror soundtrack",

        ("fear", "fantasy"):
            "dark fantasy soundtrack",

        ("fear", "war"):
            "battle soundtrack",

        # ANGER

        ("anger", "war"):
            "epic battle soundtrack",

        ("anger", "romance"):
            "breakup songs",

        ("anger", "fantasy"):
            "epic action soundtrack",

        # DISGUST
        # Treat as sadness for literary excerpts

        ("disgust", "romance"):
            "heartbreak songs",

        ("disgust", "war"):
            "tragic soundtrack",

        ("disgust", "fantasy"):
            "dark fantasy soundtrack",

        ("disgust", "mystery"):
            "psychological thriller soundtrack",

        # SURPRISE

        ("surprise", "fantasy"):
            "magical adventure soundtrack",

        ("surprise", "romance"):
            "romantic cinematic music",

        ("surprise", "war"):
            "epic orchestral soundtrack",

        # NEUTRAL

        ("neutral", "romance"):
            "acoustic love songs",

        ("neutral", "fantasy"):
            "fantasy ambient soundtrack",

        ("neutral", "mystery"):
            "ambient mystery soundtrack"
    }

    return mapping.get(
        (emotion, theme),
        f"{theme} cinematic soundtrack"
    )