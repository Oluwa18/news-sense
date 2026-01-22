import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.fetch_articles import fetch_articles
from src.analyze_sentiment import get_sentiment_score
from src.detect_alarmism import detect_alarmism
import pandas as pd

def run_pipeline():
    df = fetch_articles(query="politique")  # ou ton sujet préféré
    df["score"] = df["titre"].apply(get_sentiment_score)
    df["alert"] = df["titre"].apply(detect_alarmism)
    df.to_csv("data/articles.csv", index=False)
    print("✅ Articles analysés et sauvegardés.")

if __name__ == "__main__":
    run_pipeline()