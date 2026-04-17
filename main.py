import os
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from models.schemas import MatchInput, BettingRecommendation, MatchesResponse
from services.ai_agent import generate_betting_advice
from services.football_api import fetch_world_cup_matches

# Load environment variables carefully (API_SPORTS_KEY, etc.)
load_dotenv()

# Configure standard logging to replace print statements
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(
    title="World Cup Betting Assistant API",
    description="API for analyzing World Cup matches and recommending bets using Local AI (Ollama)",
    version="1.0.0"
)

# Configure CORS so the Next.js frontend can communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    """
    Root endpoint that provides a welcoming message and a link to the docs.
    
    Example usage:
    GET / -> returns {"message": "Welcome...", "docs_url": "/docs"}
    """
    return {
        "message": "Welcome to the World Cup Betting Assistant API!",
        "docs_url": "http://127.0.0.1:8000/docs"
    }

@app.post("/analyze_match", response_model=BettingRecommendation)
def analyze_match(match: MatchInput):
    """
    Analyze a World Cup match and generate a betting recommendation.
    
    Example Request Body:
    {
        "team_a": "Argentina",
        "team_b": "France",
        "team_a_recent_form": "W W W W W",
        "team_b_recent_form": "W W W D W",
        "odds_team_a": 2.80,
        "odds_draw": 3.10,
        "odds_team_b": 2.75,
        "additional_context": "Mbappe is in top shape, Messi is recovering from minor fatigue."
    }
    """
    logger.info(f"Received request to analyze match: {match.team_a} vs {match.team_b}")
    
    recommendation = generate_betting_advice(match)
    
    if recommendation is None:
        logger.error("Failed to generate recommendation.")
        raise HTTPException(status_code=500, detail="Failed to generate AI betting recommendation. Check local Ollama model status.")
        
    return recommendation

@app.get("/matches", response_model=MatchesResponse)
def get_matches():
    """
    Retrieve World Cup 2026 matches from the external API-Sports service.
    
    Example response:
    {
      "matches": [
        {
          "fixture_id": 123456,
          "date": "2026-06-11T20:00:00+00:00",
          "status": "NS",
          "home_team": "USA",
          "home_logo": "https://media.api-sports.io/football/teams/...",
          "away_team": "Mexico",
          "away_logo": "...",
          "home_goals": null,
          "away_goals": null
        }
      ]
    }
    """
    logger.info("Received request to fetch World Cup matches.")
    # Calls our dedicated service to fetch and parse the data
    return fetch_world_cup_matches()
