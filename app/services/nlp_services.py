from transformers import pipeline
from keybert import KeyBERT

# Initialize models only once (for performance)
sentiment_analyzer = pipeline("sentiment-analysis")
kw_model = KeyBERT()

def analyze_text(text: str):
    """
    Run sentiment + keyword extraction + escalation detection.
    """
    if not text.strip():
        return {"sentiment": "neutral", "score": 0.0, "keywords": [], "escalate": False}

    # Sentiment analysis
    sentiment_result = sentiment_analyzer(text[:512])[0]
    sentiment_label = sentiment_result["label"]
    sentiment_score = sentiment_result["score"]

    # Keyword extraction
    keywords = kw_model.extract_keywords(text, keyphrase_ngram_range=(1, 2), stop_words="english", top_n=5)
    keywords = [kw for kw, _ in keywords]

    # Escalate if sentiment is strongly negative
    escalate = sentiment_label.lower() in ["negative", "anger", "sadness", "frustration"]

    return {
        "sentiment": sentiment_label,
        "score": round(sentiment_score, 3),
        "keywords": keywords,
        "escalate": escalate
    }
