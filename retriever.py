from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import pickle

model = SentenceTransformer('all-MiniLM-L6-v2')

index = faiss.read_index('vectorstore/faiss_index.bin')

with open('data/chunks.pkl', 'rb') as f:
    chunks = pickle.load(f)

def retrieve_chunks(question, k=3):
    question_embedding = model.encode([question])

    distances, indices = index.search(
        np.array(question_embedding),
        k
    )

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results
