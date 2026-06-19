import pandas as pd
import ast
import os

print("Loading datasets...")

movies = pd.read_csv(
    "data/raw/movies_metadata.csv",
    low_memory=False
)

keywords = pd.read_csv(
    "data/raw/keywords.csv"
)

credits = pd.read_csv(
    "data/raw/credits.csv"
)

# -----------------------------
# Fix IDs
# -----------------------------

movies["id"] = pd.to_numeric(
    movies["id"],
    errors="coerce"
)

movies = movies.dropna(
    subset=["id"]
)

movies["id"] = movies["id"].astype(int)

keywords["id"] = keywords["id"].astype(int)
credits["id"] = credits["id"].astype(int)

# -----------------------------
# Merge datasets
# -----------------------------

movies = movies.merge(
    keywords,
    on="id",
    how="left"
)

movies = movies.merge(
    credits,
    on="id",
    how="left"
)

# -----------------------------
# Helpers
# -----------------------------

def extract_names(text):

    try:

        data = ast.literal_eval(text)

        return " ".join(
            [item["name"] for item in data]
        )

    except:

        return ""


def extract_director(text):

    try:

        crew = ast.literal_eval(text)

        for member in crew:

            if member["job"] == "Director":

                return member["name"]

        return ""

    except:

        return ""

# -----------------------------
# Extract fields
# -----------------------------

movies["genres"] = (
    movies["genres"]
    .fillna("[]")
    .apply(extract_names)
)

movies["keywords"] = (
    movies["keywords"]
    .fillna("[]")
    .apply(extract_names)
)

movies["cast"] = (
    movies["cast"]
    .fillna("[]")
    .apply(extract_names)
)

movies["director"] = (
    movies["crew"]
    .fillna("[]")
    .apply(extract_director)
)

# -----------------------------
# Keep useful columns
# -----------------------------

movies = movies[
    [
        "id",
        "title",
        "overview",
        "vote_average",
        "genres",
        "keywords",
        "cast",
        "director",
        "poster_path"
    ]
]

movies = movies.dropna(
    subset=["title", "overview"]
)

# -----------------------------
# Build search text
# -----------------------------

movies["search_text"] = (
    movies["title"].fillna("")
    + " "
    + movies["genres"].fillna("")
    + " "
    + movies["keywords"].fillna("")
    + " "
    + movies["cast"].fillna("")
    + " "
    + movies["director"].fillna("")
    + " "
    + movies["overview"].fillna("")
)

# -----------------------------
# Save
# -----------------------------

os.makedirs(
    "data/processed",
    exist_ok=True
)

movies.to_csv(
    "data/processed/clean_movies.csv",
    index=False
)

print(
    f"Saved {len(movies)} movies"
)