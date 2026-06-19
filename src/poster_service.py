import os
import requests
from functools import lru_cache
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv(
    "OMDB_API_KEY"
)

@lru_cache(maxsize=5000)
def get_poster_url(title):

    try:

        response = requests.get(
            "http://www.omdbapi.com/",
            params={
                "apikey": API_KEY,
                "t": title
            },
            timeout=5
        )

        data = response.json()

        poster = data.get(
            "Poster"
        )

        if (
            poster
            and poster != "N/A"
        ):
            return poster

        return None

    except:

        return None