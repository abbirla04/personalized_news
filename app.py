# app.py
import streamlit as st
from fetcher import fetch_and_save
from recommender import load_articles, build_corpus_embeddings, recommend
import os

st.set_page_config(page_title="Personalized News", layout="wide")
st.title("Personalized News Recommendation (MVP)")

if not os.path.exists("data/articles.json"):
    st.info("Fetching articles (one-time)...")
    fetch_and_save()

articles = load_articles()
st.write(f"Loaded {len(articles)} articles from RSS feeds.")

# Build embeddings (cached for session)
@st.cache_data(show_spinner=False)
def get_embeddings():
    return build_corpus_embeddings(articles)

corpus_emb = get_embeddings()

query = st.text_input("Enter your interests (comma-separated keywords)", "AI, robots, India")
k = st.slider("Number of recommendations", 1, 10, 5)

if st.button("Recommend"):
    recs = recommend(query, articles, corpus_emb, k=k)
    for r in recs:
        st.markdown(f"### [{r['title']}]({r['link']})")
        st.write(r.get('summary')[:500] + ("..." if len(r.get('summary',''))>500 else ""))
        st.caption(f"Score: {r['score']:.3f}")
