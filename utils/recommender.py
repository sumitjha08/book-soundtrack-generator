import random

emotion_queries = {
    "sadness": [
        "artist:Adele",
        "artist:Phoebe Bridgers",
        "artist:Bon Iver",
        "artist:Lewis Capaldi",
        "artist:Daughter"
    ],

    "joy": [
        "artist:Coldplay",
        "artist:OneRepublic",
        "artist:Avicii",
        "artist:Imagine Dragons"
    ],


    "fear": [
        "artist:Hans Zimmer",
        "artist:Two Steps from Hell",
        "artist:John Williams"
    ],

    "anger": [
        "intense rock music",
        "powerful workout songs",
        "aggressive soundtrack"
    ],

    "surprise": [
        "epic cinematic music",
        "adventure soundtrack",
        "fantasy soundtrack"
    ],

    "neutral": [
        "lofi study music",
        "ambient soundtrack",
        "chill instrumental music"
    ],

    "disgust": [
        "dark ambient soundtrack",
        "experimental soundtrack",
        "psychological thriller music"
    ]
}


def get_search_query(top_emotion):

    return random.choice(
        emotion_queries.get(
            top_emotion,
            ["cinematic soundtrack"]
        )
    )