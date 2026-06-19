import pandas as pd

movies = pd.read_csv(
    "data/processed/clean_movies.csv"
)

def recommend_for_group(
    movie_list
):

    combined = " ".join(
        movie_list
    ).lower()

    results = movies[
        movies["title"]
        .str.lower()
        .str.contains(
            "|".join(movie_list),
            na=False
        )
    ]

    return results.head(10)