# AI Book Soundtrack Generator

An AI-powered web application that transforms novel excerpts into personalized Spotify soundtrack recommendations.

The system analyzes the emotional tone and literary themes of a passage using Natural Language Processing (NLP), then generates a dynamic soundtrack that matches the mood and atmosphere of the text.

## Features

- Emotion Detection using Hugging Face Transformers
- Literary Theme Detection (Romance, Fantasy, Mystery, War, Horror, etc.)
- Spotify API Integration
- Dynamic Soundtrack Recommendations
- Modern Cyberpunk-Inspired User Interface
- Flask-Based Web Application
- Real-Time Text Analysis

## How It Works

1. User pastes a novel excerpt into the application.
2. The NLP module analyzes the emotional tone of the text.
3. A theme detection module identifies literary themes.
4. The recommendation engine combines emotion and theme information.
5. Spotify API is queried for matching music.
6. The user receives a curated soundtrack with album artwork and direct Spotify links.

### System Architecture

User Input
↓
Emotion Detection (Transformers)
↓
Theme Detection
↓
Recommendation Engine
↓
Spotify API
↓
Soundtrack Results

## Technologies Used

### Backend

- Python
- Flask

### AI & NLP

- Hugging Face Transformers
- PyTorch

### APIs

- Spotify Web API
- Spotipy

### Frontend

- HTML
- CSS
- Jinja Templates

## Installation

### Clone Repository

git clone https://github.com/sumitjha08/book-soundtrack-generator.git

cd book-soundtrack-generator

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

Windows:

venv\Scripts\activate

Mac/Linux:

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

### Create Environment Variables

Create a `.env` file in the project root:

SPOTIFY_CLIENT_ID=your_client_id

SPOTIFY_CLIENT_SECRET=your_client_secret

### Run Application

python app.py

The application will be available at:

http://127.0.0.1:5000

## Project Structure

book-soundtrack-generator/

├── app.py

├── requirements.txt

├── .env

├── static/

│ └── style.css

├── templates/

│ ├── index.html

│ └── results.html

└── utils/

```
├── emotion.py

├── theme_detector.py

├── query_builder.py

└── spotify_service.py
```

## Future Improvements

- More advanced theme detection models
- Multi-emotion soundtrack generation
- Playlist creation and export
- User accounts and saved playlists
- Genre customization
- Spotify playlist generation

## Author

Developed as a CS50 Final Project.

Created by Sumit Jha.

## Homepage

![Homepage](screenshots/homepage.png)

## Results

![Results](screenshots/results.png)
