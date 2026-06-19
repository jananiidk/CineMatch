import pandas as pd
import faiss
import pickle
import numpy as np

from sentence_transformers import SentenceTransformer

print("Loading search engine...")

movies = pd.read_csv(
    "data/processed/clean_movies.csv"
)

index = faiss.read_index(
    "models/movie_index.faiss"
)

with open(
    "models/movie_embeddings.pkl",
    "rb"
) as f:

    movie_embeddings = pickle.load(f)

movie_embeddings = np.array(
    movie_embeddings
).astype(
    "float32"
)

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def semantic_search(
    query,
    top_k=10
):

    query_vector = model.encode(
        [query]
    ).astype(
        "float32"
    )

    distances, indices = index.search(
        query_vector,
        top_k
    )

    return movies.iloc[
        indices[0]
    ]


def recovery_search(
    description
):

    return semantic_search(
        description,
        top_k=10
    )


def movie_search(
    movie_name
):

    results = movies[
        movies["title"]
        .str.contains(
            movie_name,
            case=False,
            na=False
        )
    ]

    return results.head(
        10
    )


def get_movie_embedding(
    movie_title
):

    matches = movies[
        movies["title"]
        .str.lower()
        ==
        movie_title.lower()
    ]

    if len(matches) == 0:

        return None

    idx = matches.index[0]

    return movie_embeddings[idx]