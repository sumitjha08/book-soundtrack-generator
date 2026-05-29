from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None,
)

def detect_emotion(text):
    results = classifier(text[:512])
    return results 

sample = """
The rain poured endlessly as she sat alone,
holding the final letter he had written.
"""

print(detect_emotion(sample))