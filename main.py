from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import List
import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from src.search_engine import movie_search, recovery_search, semantic_search
from src.mood_engine import mood_search
from src.group_engine import group_recommend
from src.playlist_engine import recommend_playlist
from src.poster_service import get_poster_url

app = FastAPI(title="CineMatch API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve the frontend HTML
app.mount("/static", StaticFiles(directory="static"), name="static")


# ── Request models ──────────────────────────────────────────

class RecoveryRequest(BaseModel):
    desc: str
    top_k: int = 10

class MoodRequest(BaseModel):
    feeling: str
    top_k: int = 10

class GroupRequest(BaseModel):
    movies: List[str]
    top_k: int = 10

class PlaylistRequest(BaseModel):
    movies: List[str]


# ── Helpers ─────────────────────────────────────────────────

def df_to_json(df, with_poster: bool = True):
    """Convert a movies DataFrame slice to a JSON-safe list."""
    records = []
    for _, row in df.iterrows():
        d = {
            "title":        str(row.get("title", "")),
            "overview":     str(row.get("overview", "")),
            "vote_average": round(float(row.get("vote_average", 0)), 1),
            "genres":       str(row.get("genres", "")),
            "director":     str(row.get("director", "")),
            "poster":       None,
        }
        if with_poster:
            d["poster"] = get_poster_url(d["title"])
        records.append(d)
    return records


# ── Routes ──────────────────────────────────────────────────

@app.get("/")
def root():
    return FileResponse("static/index.html")


@app.get("/api/search")
def search(q: str, top_k: int = 10):
    try:
        results = movie_search(q).head(top_k)
        return {"results": df_to_json(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/recovery")
def recovery(req: RecoveryRequest):
    try:
        results = recovery_search(req.desc)
        return {"results": df_to_json(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/mood")
def mood(req: MoodRequest):
    try:
        results = mood_search(req.feeling, top_k=req.top_k)
        return {"results": df_to_json(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/group")
def group(req: GroupRequest):
    try:
        results = group_recommend(req.movies, top_k=req.top_k)
        if results is None:
            return {"results": [], "error": "No matching movies found. Check spelling."}
        return {"results": df_to_json(results)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/playlist")
def playlist(req: PlaylistRequest):
    try:
        result = recommend_playlist(req.movies)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))