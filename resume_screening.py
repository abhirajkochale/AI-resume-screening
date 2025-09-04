import pdfplumber
import re
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer
from functools import lru_cache

@lru_cache(maxsize=1)
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\+\#\.\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

@lru_cache(maxsize=128)
def extract_text_from_pdf(file_bytes):
    text = ""
    with pdfplumber.open(file_bytes) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return clean_text(text)

@lru_cache(maxsize=256)
def get_embedding(text):
    model = load_model()
    return model.encode([text])[0]

def rank_resumes(job_description, resumes, file_names):
    job_embedding = get_embedding(clean_text(job_description))
    resume_embeddings = [get_embedding(r) for r in resumes]
    cosine_sim = cosine_similarity([job_embedding], resume_embeddings).flatten()
    results = [(file_names[i], round(score, 4)) for i, score in enumerate(cosine_sim)]
    results.sort(key=lambda x: x[1], reverse=True)
    return results
