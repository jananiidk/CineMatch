# CineMatch

CineMatch is an AI powered movie recommendation platform that helps users discover movies through natural language search, mood-based recommendations, group watch suggestions, and movie personality matching.

## Features

-  Smart Movie Search
-  Movie Recovery Search (find movies from plot descriptions)
-  Mood-Based Recommendations
- Group Watch Recommendations
- Cinema Personality & Playlist Matching
- 🖼 Movie Posters via OMDb API

## Tech Stack

- Python
- Streamlit
- FastAPI
- FAISS
- Sentence Transformers
- Pandas

## Run Locally
get the dataset from https://www.kaggle.com/datasets/rounakbanik/the-movies-dataset
### Install Dependencies

```bash
pip install -r requirements.txt
```

### Add Environment Variable

Create a `.env` file:

```env
OMDB_API_KEY=YOUR_API_KEY
```

### Run Streamlit App

```bash
streamlit run app.py
```

### Run FastAPI Backend

```bash
uvicorn main:app --reload
```
