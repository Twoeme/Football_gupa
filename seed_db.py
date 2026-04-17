"""
seed_db.py — Fetches World Cup 2026 fixtures from API-Sports and stores them
in the local SQLite database (world_cup.db).

Run once (or whenever you want a live update from the API):
    python seed_db.py

If the API returns 0 fixtures (schedule not yet published / free-tier limit),
the script automatically falls back to the built-in static schedule so your
app always has data to display.

This costs exactly 1 API request against your 100-per-day limit.
"""
import os
import sys
import json
import logging
import requests
from pathlib import Path
from dotenv import load_dotenv

# Make sure we can import from the project root
sys.path.insert(0, str(Path(__file__).parent))

from models.schemas import MatchOverview
from services.database import upsert_matches, count_matches

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s — %(levelname)s — %(message)s"
)
logger = logging.getLogger(__name__)

load_dotenv()

API_URL = "https://v3.football.api-sports.io/fixtures"
LEAGUE_ID = 1      # FIFA World Cup
SEASON = 2026


def fetch_and_seed() -> None:
    """
    Fetches all World Cup 2026 fixtures from API-Sports (1 request) and
    writes every match into world_cup.db via the upsert helper.
    Falls back to the built-in static schedule if the API returns 0 fixtures.
    """
    api_key = os.environ.get("API_SPORTS_KEY")
    if not api_key:
        logger.warning("API_SPORTS_KEY is not set — falling back to static schedule.")
        _run_static_fallback()
        return

    headers = {
        "x-rapidapi-host": "v3.football.api-sports.io",
        "x-rapidapi-key": api_key,
    }
    params = {"league": LEAGUE_ID, "season": SEASON}

    logger.info(f"Fetching fixtures for league={LEAGUE_ID}, season={SEASON} …")
    try:
        response = requests.get(API_URL, headers=headers, params=params, timeout=20)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {e} — falling back to static schedule.")
        _run_static_fallback()
        return

    data = response.json()

    # --- Debug: show the raw API counts so we know what came back -------
    results_count = data.get("results", 0)
    errors = data.get("errors", {})
    logger.info(f"API reported {results_count} result(s). Errors: {errors}")

    if errors:
        logger.error(f"API returned errors: {json.dumps(errors, indent=2)}")
        logger.info("Falling back to static schedule.")
        _run_static_fallback()
        return

    raw_matches = data.get("response", [])
    if not raw_matches:
        logger.warning(
            "API returned 0 fixtures. The 2026 World Cup schedule may not be "
            "published yet, or your subscription tier may not include it.\n"
            "Automatically loading built-in static schedule instead."
        )
        logger.info("Raw response preview:")
        logger.info(json.dumps(data, indent=2)[:2000])
        _run_static_fallback()
        return

    # --- Parse each fixture into our Pydantic model ----------------------
    matches: list[MatchOverview] = []
    for item in raw_matches:
        fixture = item.get("fixture", {})
        teams   = item.get("teams", {})
        goals   = item.get("goals", {})
        home    = teams.get("home", {})
        away    = teams.get("away", {})

        matches.append(MatchOverview(
            fixture_id = fixture.get("id"),
            date       = fixture.get("date"),
            status     = fixture.get("status", {}).get("short", "NS"),
            home_team  = home.get("name", "Unknown"),
            home_logo  = home.get("logo", ""),
            away_team  = away.get("name", "Unknown"),
            away_logo  = away.get("logo", ""),
            home_goals = goals.get("home"),
            away_goals = goals.get("away"),
        ))

    written = upsert_matches(matches)
    total   = count_matches()
    logger.info(f"Live seed complete — wrote {written} fixture(s) from API. DB now holds {total} match(es).")


def _run_static_fallback() -> None:
    """Imports and runs the static seeder as a fallback when the API is unavailable."""
    try:
        from seed_static import seed_static
        logger.info("Running built-in static seed …")
        seed_static()
    except Exception as e:
        logger.error(f"Static fallback also failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    fetch_and_seed()
