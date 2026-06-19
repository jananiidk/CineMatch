import os
import pickle
import pandas as pd
import faiss
import numpy as np

from sentence_transformers import SentenceTransformer

print("Loading processed movies...")

movies = pd.read_csv(
    "data/processed/clean_movies.csv"
)

print("Loading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

texts = (
    movies["search_text"]
    .fillna("")
    .tolist()
)

print("Generating embeddings...")

embeddings = model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True,
    convert_to_numpy=True
)

embeddings = embeddings.astype(
    "float32"
)

print("Building FAISS index...")

index = faiss.IndexFlatL2(
    embeddings.shape[1]
)

index.add(
    embeddings
)

os.makedirs(
    "models",
    exist_ok=True
)

faiss.write_index(
    index,
    "models/movie_index.faiss"
)

with open(
    "models/movie_embeddings.pkl",
    "wb"
) as f:

    pickle.dump(
        embeddings,
        f
    )

print("Done.")
print(
    f"Indexed {len(movies)} movies"
)