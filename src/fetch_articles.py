import requests
import pandas as pd
from config import NEWS_API_KEY

def fetch_articles(query="actualité", page_size=50, language="fr"):
    url = (
        f"https://newsapi.org/v2/everything?"
        f"q={query}&pageSize={page_size}&language={language}&apiKey={NEWS_API_KEY}"
    )
    response = requests.get(url)
    articles = response.json().get("articles", [])

    data = []
    for article in articles:
        data.append({
            "titre": article["title"],
            "source": article["source"]["name"]
        })
    df = pd.DataFrame(data)
    return df