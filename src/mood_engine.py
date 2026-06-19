from src.search_engine import semantic_search


def mood_search(
    feeling,
    top_k=10
):

    query = f"""
    Movies suitable for someone who feels:

    {feeling}

    Emotional themes
    Relationships
    Human experiences
    Atmosphere
    Comfort
    Personal growth
    Life situations
    """

    return semantic_search(
        query,
        top_k=top_k
    )