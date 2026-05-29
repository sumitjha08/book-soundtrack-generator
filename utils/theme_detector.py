def detect_theme(text):

    text = text.lower()

    themes = {

        "romance": [
            "love",
            "kiss",
            "heart",
            "romantic",
            "relationship",
            "boyfriend",
            "girlfriend"
        ],

        "fantasy": [
            "dragon",
            "magic",
            "kingdom",
            "wizard",
            "sword",
            "castle"
        ],

        "mystery": [
            "murder",
            "detective",
            "clue",
            "secret",
            "crime"
        ],

        "war": [
            "battle",
            "army",
            "soldier",
            "war",
            "king"
        ],

        "horror": [
            "blood",
            "monster",
            "scream",
            "ghost",
            "shadow"
        ]
    }

    scores = {}

    for theme, keywords in themes.items():
        scores[theme] = 0
        for keyword in keywords:
            if keyword in text:
                scores[theme] += 1

    return max(scores, key=scores.get)