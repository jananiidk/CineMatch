import pandas as pd
from collections import Counter

movies = pd.read_csv(
    "data/processed/clean_movies.csv"
)

PLAYLISTS = {

    "Science Fiction": {
        "personality":
        "🚀 Cosmic Explorer",

        "spotify":
        "https://open.spotify.com/playlist/4oM0uX7xVwa9rZ72E4H5Cc?si=579740e8c95e49e9",

        "description":
        "You love sci-fi, exploration and big ideas."
    },

    "Thriller": {
        "personality":
        "🔪 Edge-of-Seat Thrill Seeker",

        "spotify":
        "https://open.spotify.com/playlist/1s3FOUEAILgVDL1heSdbjc?si=213b40049f6e43c7",

        "description":
        "You love suspense, tension and mind-bending twists."
    },

    "Horror": {
        "personality":
        "👻 Horror Lover",

        "spotify":
        "https://open.spotify.com/playlist/1s3FOUEAILgVDL1heSdbjc?si=213b40049f6e43c7",

        "description":
        "You enjoy suspense, horror and dark stories."
    },

    "Romance": {
        "personality":
        "❤️ Romantic Dreamer",

        "spotify":
        "https://open.spotify.com/playlist/11jGKZ2mrRqpRegQhgqdex?si=c85e255e94954e57",

        "description":
        "You enjoy love stories and emotional connections."
    },

    "Drama": {
        "personality":
        "🎭 Deep Thinker",

        "spotify":
        "https://open.spotify.com/playlist/3ML8INciEgmnRuBUXKahx0?si=a4531fa0f55843d7",

        "description":
        "You enjoy emotional and character-driven stories."
    },

    "Action": {
        "personality":
        "🔥 Action Junkie",

        "spotify":
        "https://open.spotify.com/playlist/05tM21xhUzRc6oZjpks6Bo?si=8b0f64e3f011499d",

        "description":
        "You love adrenaline and excitement."
    },

    "Comedy": {
        "personality":
        "😂 Feel-Good Escapist",

        "spotify":
        "https://open.spotify.com/playlist/1H652MRhTK1BMpHLOMuPPf?si=0e4a45ff68264176",

        "description":
        "You enjoy fun and laughter."
    },

    "Adventure": {
        "personality":
        "🌍 Wanderer",

        "spotify":
        "https://open.spotify.com/playlist/6lMO9vUsNn1XUT0QEZ2eoh?si=9b47818e83d44c40",

        "description":
        "You enjoy adventure and discovery."
    }
}


GENRE_MAP = {
    "Science Fiction": "Science Fiction",
    "Fantasy": "Science Fiction",
    "Horror": "Horror",
    "Mystery": "Horror",
    "Thriller": "Thriller",
    "Romance": "Romance",
    "Drama": "Drama",
    "Comedy": "Comedy",
    "Adventure": "Adventure",
    "Action": "Action",
    "Crime": "Drama",
    "Family": "Comedy",
    "Animation": "Comedy",
    "TV Movie": "Drama",
}

# Multi-word genres that appear in the CSV — must be normalised before splitting
MULTI_WORD_GENRES = ["Science Fiction", "TV Movie"]


def parse_genres(genres_raw):
    """Parse the space-separated genre string, handling multi-word genres."""
    if not isinstance(genres_raw, str) or not genres_raw.strip():
        return []

    text = genres_raw.strip()

    # Replace known multi-word genres with an underscore version so they
    # survive the space-split, then restore them afterwards.
    for mg in MULTI_WORD_GENRES:
        text = text.replace(mg, mg.replace(" ", "_"))

    tokens = text.split()

    return [t.replace("_", " ") for t in tokens]


def get_movie_genres(movie_title):

    match = movies[
        movies["title"]
        .str.lower()
        .str.contains(
            movie_title.lower(),
            na=False,
            regex=False
        )
    ]

    if len(match) == 0:
        return []

    return parse_genres(match.iloc[0]["genres"])


def recommend_playlist(favorite_movies):

    votes = Counter()

    for movie in favorite_movies:

        genres = get_movie_genres(movie)

        if not genres:
            continue

        # Priority order — higher index = higher priority
        # So if a movie has both Comedy and Romance, Romance wins
        PRIORITY = [
            "Drama",
            "Comedy",
            "Adventure",
            "Action",
            "Science Fiction",
            "Thriller",
            "Romance",
            "Horror",
        ]

        best_category = None
        best_priority = -1

        for genre in genres:
            category = GENRE_MAP.get(genre)
            if category and PRIORITY.index(category) > best_priority:
                best_category = category
                best_priority = PRIORITY.index(category)

        if best_category is None:
            best_category = "Drama"

        votes[best_category] += 1

    if len(votes) == 0:
        return {
            "winner": "🎬 Cinephile",
            "description": "We couldn't match your movies in our database. Try checking the spelling!",
            "spotify": "",
            "top3": []
        }

    total = sum(votes.values())

    ranked = sorted(
        [(genre, round((count / total) * 100, 1)) for genre, count in votes.items()],
        key=lambda x: x[1],
        reverse=True
    )

    winner_genre = ranked[0][0]

    personality = PLAYLISTS.get(
        winner_genre,
        {
            "personality": "🎬 Cinephile",
            "description": "You have eclectic taste in movies.",
            "spotify": ""
        }
    )

    return {
        "winner": personality["personality"],
        "description": personality["description"],
        "spotify": personality["spotify"],
        "top3": ranked[:3]
    }