# fetcher.py
import feedparser
import json
from datetime import datetime

FEEDS = [
    "http://feeds.bbci.co.uk/news/rss.xml",
    "http://feeds.reuters.com/reuters/topNews",
    "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"
]

def fetch_and_save(path="data/articles.json", max_per_feed=20):
    articles = []
    for url in FEEDS:
        d = feedparser.parse(url)
        for entry in d.entries[:max_per_feed]:
            articles.append({
                "title": entry.get("title", ""),
                "summary": entry.get("summary", "") if entry.get("summary") else entry.get("description", ""),
                "link": entry.get("link", ""),
                "published": entry.get("published", str(datetime.utcnow()))
            })
    with open(path, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)
    return articles

if __name__ == "__main__":
    fetch_and_save()
    print("Fetched articles saved to data/articles.json")
