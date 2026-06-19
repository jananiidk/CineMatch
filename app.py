import streamlit as st
from src.poster_service import (
    get_poster_url
)
from src.search_engine import (
    recovery_search,
    movie_search
)

from src.mood_engine import (
    mood_search
)

from src.group_engine import (
    group_recommend
)
from src.playlist_engine import (
    recommend_playlist
)
st.set_page_config(
    page_title="CineMatch",
    layout="wide"
)


st.title("🎬 CineMatch")

st.markdown(
    "AI-Powered Movie Discovery Platform"
)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        " Smart Search",
        " Recovery Search",
        " Mood Engine",
        " Group Watch",
        " Sound Track Match"
    ]
)


def display_movies(results):

    for _, movie in results.iterrows():

        poster_url = get_poster_url(
        movie["title"]
        )

        col1, col2 = st.columns(
            [1, 3]
        )

        with col1:

           if poster_url:

             st.image(
            poster_url,
            width=220
           )

           else:

             st.write(
            "🎬 Poster unavailable"
            )

        with col2:

            st.subheader(
                movie["title"]
            )

            st.write(
                f"⭐ Rating: {round(float(movie['vote_average']),1)}"
            )

            st.write(
                f"🎬 Director: {movie['director']}"
            )

            genres = str(
                movie["genres"]
            )

            st.write(
                f"🎭 Genre: {genres}"
            )

            st.write(
                movie["overview"]
            )

        st.divider()
# --------------------------------------------------
# SMART SEARCH
# --------------------------------------------------

with tab1:

    st.header(
        "Search by Movie Title"
    )

    search_query = st.text_input(
        "Movie title"
    )

    if search_query:

        results = movie_search(
            search_query
        )

        display_movies(
            results
        )


# --------------------------------------------------
# RECOVERY SEARCH
# --------------------------------------------------

with tab2:

    st.header(
        "Find a Movie You Can't Remember"
    )

    query = st.text_area(
        "Describe what you remember"
    )

    if st.button(
        "Find Movie"
    ):

        results = recovery_search(
            query
        )

        display_movies(
            results
        )


# --------------------------------------------------
# MOOD ENGINE
# --------------------------------------------------

with tab3:

    st.header(
        "Movie Mood Engine"
    )

    feeling = st.text_area(
        "How are you feeling?"
    )

    if st.button(
        "Recommend Based on Mood"
    ):

        results = mood_search(
            feeling
        )

        display_movies(
            results
        )


# --------------------------------------------------
# GROUP WATCH
# --------------------------------------------------

with tab4:

    st.header(
        "Find a Movie Everyone Will Enjoy"
    )

    friend_count = st.slider(
        "Number of Friends",
        2,
        6,
        3
    )

    favorite_movies = []

    for i in range(friend_count):

        movie = st.text_input(
            f"Friend {i+1} Favorite Movie"
        )

        if movie:

            favorite_movies.append(
                movie
            )

    if st.button(
        "Find Common Watch"
    ):

        results = group_recommend(
            favorite_movies
        )

        if results is not None:

            display_movies(
                results
            )
with tab5:

    st.header(
        "🎵 Cinema Personality"
    )

    movie_input = st.text_area(
        "Enter your Top 4 Movies (one per line)",
        placeholder="e.g.\nInception\nThe Notebook\nAlien\nThe Dark Knight"
    )

    if st.button(
        "Discover My Personality"
    ):

        movie_list = [
            movie.strip()
            for movie in movie_input.split("\n")
            if movie.strip()
        ]

        if len(movie_list) == 0:

            st.warning(
                "Please enter at least one movie."
            )

        else:

            try:

                result = recommend_playlist(
                    movie_list
                )

                st.markdown("---")

                st.markdown(
                    f"## {result['winner']}"
                )

                st.markdown(
                    result["description"]
                )

                if result.get("top3"):

                    st.markdown(
                        "**Your Genre Breakdown:**"
                    )

                    for genre, pct in result["top3"]:

                        st.progress(
                            int(pct),
                            text=f"{genre} — {pct}%"
                        )

                if result.get("spotify") and result["spotify"] != "YOUR_SPOTIFY_LINK":

                    st.markdown(
                        f"[🎧 Open Your Spotify Playlist]({result['spotify']})",
                        unsafe_allow_html=False
                    )

                else:

                    st.info(
                        "Spotify playlist coming soon for this personality!"
                    )

            except Exception as e:

                st.error(
                    f"Something went wrong: {str(e)}"
                )