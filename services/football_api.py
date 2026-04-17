import os
import json
import time
import requests
import logging
from pathlib import Path
from fastapi import HTTPException
from models.schemas import MatchOverview, MatchesResponse
from services.database import get_all_matches, upsert_matches, count_matches

logger = logging.getLogger(__name__)

API_URL = "https://v3.football.api-sports.io"
LEAGUE_ID = 1
SEASON = 2026

# Legacy JSON cache - kept so we don't break anything, but DB takes priority
CACHE_FILE = Path("world_cup_cache.json")
CACHE_DURATION = 86400  # 24 hours in seconds


def parse_raw_api_response(data: dict) -> list[MatchOverview]:
    """
    Parses raw JSON from API-Sports into a list of MatchOverview objects.
    Separating this lets us reuse the logic from both the seeder and here.
    """
    if "response" not in data:
        logger.error(f"Unexpected response format: {data}")
        raise HTTPException(status_code=500, detail="Invalid data received from external API.")

    matches_list = []
    for item in data["response"]:
        fixture   = item.get("fixture", {})
        teams     = item.get("teams", {})
        goals     = item.get("goals", {})
        home_team = teams.get("home", {})
        away_team = teams.get("away", {})

        matches_list.append(MatchOverview(
            fixture_id = fixture.get("id"),
            date       = fixture.get("date"),
            status     = fixture.get("status", {}).get("short", "NS"),
            home_team  = home_team.get("name", "Unknown Home"),
            home_logo  = home_team.get("logo", ""),
            away_team  = away_team.get("name", "Unknown Away"),
            away_logo  = away_team.get("logo", ""),
            home_goals = goals.get("home"),
            away_goals = goals.get("away"),
        ))
    return matches_list


def _fetch_from_api() -> list[MatchOverview]:
    """
    Calls the external API-Sports endpoint (costs 1 daily request) and
    persists results to both the SQLite DB and the legacy JSON cache.
    """
    api_key = os.environ.get("API_SPORTS_KEY")
    if not api_key:
        logger.error("API_SPORTS_KEY environment variable is not set.")
        raise HTTPException(
            status_code=500,
            detail="API-Sports key is missing. Add API_SPORTS_KEY to your .env file."
        )

    headers = {
        "x-rapidapi-host": "v3.football.api-sports.io",
        "x-rapidapi-key": api_key,
    }
    params = {"league": LEAGUE_ID, "season": SEASON}

    try:
        response = requests.get(f"{API_URL}/fixtures", headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()

        # Persist to legacy JSON cache
        try:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f)
            logger.info("Updated legacy JSON cache.")
        except Exception as e:
            logger.warning(f"Could not write JSON cache: {e}")

        matches = parse_raw_api_response(data)

        # Persist to SQLite DB so future calls are free
        if matches:
            upsert_matches(matches)
            logger.info(f"Persisted {len(matches)} matches to SQLite DB.")

        return matches

    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching data from API-Sports: {e}")
        raise HTTPException(status_code=502, detail="Failed to retrieve data from football API.")


def fetch_world_cup_matches() -> MatchesResponse:
    """
    Returns the World Cup 2026 fixture list using the following priority:
      1. SQLite DB  (zero API cost — always preferred)
      2. Legacy JSON cache  (if DB is empty and cache is fresh)
      3. Live API call  (last resort — costs 1 daily request, then seeds the DB)
    """
    # --- Priority 1: SQLite DB -------------------------------------------
    db_count = count_matches()
    if db_count > 0:
        matches = get_all_matches()
        logger.info(f"Serving {len(matches)} matches from SQLite DB.")
        return MatchesResponse(matches=matches)

    # --- Priority 2: Legacy JSON cache -----------------------------------
    if CACHE_FILE.exists():
        if time.time() - CACHE_FILE.stat().st_mtime < CACHE_DURATION:
            try:
                with open(CACHE_FILE, "r", encoding="utf-8") as f:
                    cached_data = json.load(f)
                matches = parse_raw_api_response(cached_data)
                if matches:
                    upsert_matches(matches)   # seed the DB while we're here
                    logger.info("Served from JSON cache and seeded DB.")
                    return MatchesResponse(matches=matches)
            except Exception as e:
                logger.warning(f"Could not read JSON cache: {e}")

    # --- Priority 3: Live API call --------------------------------------
    logger.info("DB and cache empty — fetching live from API-Sports.")
    matches = _fetch_from_api()
    return MatchesResponse(matches=matches)


def parse_matches_data(data: dict) -> MatchesResponse:
    """Parses raw JSON from API-Sports into our Pydantic schema."""
    if "response" not in data:
        logger.error(f"Unexpected response format: {data}")
        raise HTTPException(status_code=500, detail="Invalid data received from external API.")
        
    matches_list = []
    for item in data["response"]:
        fixture = item.get("fixture", {})
        teams = item.get("teams", {})
        goals = item.get("goals", {})
        
        home_team = teams.get("home", {})
        away_team = teams.get("away", {})
        
        match_overview = MatchOverview(
            fixture_id=fixture.get("id"),
            date=fixture.get("date"),
            status=fixture.get("status", {}).get("short", "NS"),
            home_team=home_team.get("name", "Unknown Home"),
            home_logo=home_team.get("logo", ""),
            away_team=away_team.get("name", "Unknown Away"),
            away_logo=away_team.get("logo", ""),
            home_goals=goals.get("home"),
            away_goals=goals.get("away")
        )
        matches_list.append(match_overview)
        
    return MatchesResponse(matches=matches_list)

def fetch_world_cup_matches() -> MatchesResponse:
    """
    Fetches the 2026 World Cup fixtures, using a local JSON cache to prevent 
    hitting the 100 daily requests limit.
    """
    # 1. Check if we have a fresh cache
    if CACHE_FILE.exists():
        if time.time() - CACHE_FILE.stat().st_mtime < CACHE_DURATION:
            try:
                with open(CACHE_FILE, "r", encoding="utf-8") as f:
                    cached_data = json.load(f)
                logger.info("Serving World Cup matches from local JSON cache.")
                return parse_matches_data(cached_data)
            except Exception as e:
                logger.error(f"Failed to read cache file, proceeding with fresh fetch: {e}")

    # 2. Fetch fresh data since cache is missing or stale
    api_key = os.environ.get("API_SPORTS_KEY")
    if not api_key:
        logger.error("API_SPORTS_KEY environment variable is not set.")
        raise HTTPException(
            status_code=500, 
            detail="API-Sports key is missing in server configuration. Please add it to your environment."
        )

    headers = {
        "x-rapidapi-host": "v3.football.api-sports.io",
        "x-rapidapi-key": api_key
    }
    
    url = f"{API_URL}/fixtures"
    params = {
        "league": LEAGUE_ID,
        "season": SEASON
    }
    
    try:
        response = requests.get(url, headers=headers, params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        # 3. Save the fresh data to cache
        try:
            with open(CACHE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f)
            logger.info("Successfully updated local matches cache.")
        except Exception as e:
            logger.error(f"Failed to write cache file: {e}")
            
        logger.info(f"Successfully fetched fresh matches from API-Sports.")
        return parse_matches_data(data)
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching data from API-Sports: {e}")
        raise HTTPException(status_code=502, detail="Failed to retrieve data from football API.")
