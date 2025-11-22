# embedder.py
from sentence_transformers import SentenceTransformer
import numpy as np

MODEL = None
def get_model():
    global MODEL
    if MODEL is None:
        MODEL = SentenceTransformer('all-MiniLM-L6-v2')
    return MODEL

def embed_texts(texts):
    model = get_model()
    return model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
