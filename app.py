from flask import Flask, render_template, request
from utils.emotion import detect_emotion
from utils.recommender import get_search_query
from utils.spotify_service import get_tracks
from utils.theme_detector import detect_theme
from utils.query_builder import build_query


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    excerpt = request.form['excerpt']
    emotions = detect_emotion(excerpt)[0]
    theme = detect_theme(excerpt)
    top_emotion = emotions[0]['label']
    emotion_aliases = {
        "disgust": "sadness",
        "surprise": "neutral"
    }
    top_emotion = emotion_aliases.get(
        top_emotion,
        top_emotion
    )
    search_query = build_query(top_emotion, theme)
    songs = get_tracks(search_query)

    return render_template(
        "results.html",
        excerpt=excerpt,
        emotions=emotions,
        theme=theme,
        songs=songs,
        top_emotion=top_emotion
    )

if __name__ == '__main__':
    app.run()

