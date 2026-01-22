
from textblob import TextBlob

def get_sentiment_score(text):
    blob = TextBlob(text)
    return round(blob.sentiment.polarity, 2)  # de -1 à +1