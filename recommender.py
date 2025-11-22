# recommender.py
import json
import numpy as np
from embedder import embed_texts

def load_articles(path="data/articles.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def build_corpus_embeddings(articles):
    corpus = [a['title'] + ". " + (a.get('summary') or "") for a in articles]
    emb = embed_texts(corpus)
    return emb

def recommend(user_query, articles, corpus_emb, k=5):
    user_emb = embed_texts([user_query])[0]
    sims = (corpus_emb @ user_emb) / (np.linalg.norm(corpus_emb, axis=1) * np.linalg.norm(user_emb) + 1e-10)
    idx = np.argsort(-sims)[:k]
    return [{"score": float(sims[i]), **articles[i]} for i in idx]
