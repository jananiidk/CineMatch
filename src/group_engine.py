import pandas as pd
import numpy as np
import faiss
import pickle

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
).astype("float32")


def get_movie_index(movie_title):

    matches = movies[
        movies["title"]
        .str.lower()
        ==
        movie_title.lower()
    ]

    if len(matches) == 0:

        return None

    return matches.index[0]


def group_recommend(
    favorite_movies,
    top_k=10
):

    embedding_list = []

    for movie in favorite_movies:

        idx = get_movie_index(movie)

        if idx is not None:

            embedding_list.append(
                movie_embeddings[idx]
            )

    if len(embedding_list) == 0:

        return None

    group_vector = np.mean(
        embedding_list,
        axis=0
    )

    group_vector = (
        group_vector
        .reshape(1, -1)
        .astype("float32")
    )

    distances, indices = index.search(
        group_vector,
        100
    )

    recommendations = movies.iloc[
        indices[0]
    ].copy()

    recommendations = recommendations[
        ~recommendations["title"]
        .isin(favorite_movies)
    ]

    recommendations = recommendations.drop_duplicates(
        subset=["title"]
    )

    recommendations = recommendations.sort_values(
        by="vote_average",
        ascending=False
    )

    return recommendations.head(
        top_k
    )