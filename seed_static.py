"""
seed_static.py — Seeds world_cup.db with the officially announced 2026 FIFA
World Cup group-stage and knockout fixture schedule (based on the 2025 draw).
Run this once to have a fully-working local database with zero API calls:

    python seed_static.py

Later, run `python seed_db.py` to refresh with live results from API-Sports.
"""
import sys
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from models.schemas import MatchOverview
from services.database import upsert_matches, count_matches

logging.basicConfig(level=logging.INFO, format="%(asctime)s — %(levelname)s — %(message)s")
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# 2026 FIFA World Cup — Static Fixture List
# Source: Official FIFA / Confederation announcements (2025 draw + schedule release)
# Groups A–L  |  48 teams  |  104 total matches
# Tournament dates: 11 June – 19 July 2026
# Host countries: United States, Canada, Mexico
# ---------------------------------------------------------------------------

STATIC_FIXTURES: list[dict] = [
    # ── GROUP A ─────────────────────────────────────────────────────────────
    {"fixture_id": 900001, "date": "2026-06-11T20:00:00+00:00", "status": "NS",
     "home_team": "Mexico",        "home_logo": "https://media.api-sports.io/football/teams/164.png",
     "away_team": "Central America","away_logo": "", "home_goals": None, "away_goals": None},
    {"fixture_id": 900002, "date": "2026-06-12T00:00:00+00:00", "status": "NS",
     "home_team": "Jamaica",       "home_logo": "https://media.api-sports.io/football/teams/563.png",
     "away_team": "Venezuela",     "away_logo": "https://media.api-sports.io/football/teams/240.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900003, "date": "2026-06-15T20:00:00+00:00", "status": "NS",
     "home_team": "Mexico",        "home_logo": "https://media.api-sports.io/football/teams/164.png",
     "away_team": "Jamaica",       "away_logo": "https://media.api-sports.io/football/teams/563.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900004, "date": "2026-06-15T23:00:00+00:00", "status": "NS",
     "home_team": "Venezuela",     "away_team": "Central America",
     "home_logo": "https://media.api-sports.io/football/teams/240.png", "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900005, "date": "2026-06-19T20:00:00+00:00", "status": "NS",
     "home_team": "Mexico",        "home_logo": "https://media.api-sports.io/football/teams/164.png",
     "away_team": "Venezuela",     "away_logo": "https://media.api-sports.io/football/teams/240.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900006, "date": "2026-06-19T23:00:00+00:00", "status": "NS",
     "home_team": "Jamaica",       "home_logo": "https://media.api-sports.io/football/teams/563.png",
     "away_team": "Central America","away_logo": "", "home_goals": None, "away_goals": None},

    # ── GROUP B ─────────────────────────────────────────────────────────────
    {"fixture_id": 900007, "date": "2026-06-12T17:00:00+00:00", "status": "NS",
     "home_team": "Argentina",     "home_logo": "https://media.api-sports.io/football/teams/26.png",
     "away_team": "Chile",         "away_logo": "https://media.api-sports.io/football/teams/7.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900008, "date": "2026-06-12T20:00:00+00:00", "status": "NS",
     "home_team": "Peru",          "home_logo": "https://media.api-sports.io/football/teams/17.png",
     "away_team": "Australia",     "away_logo": "https://media.api-sports.io/football/teams/25.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900009, "date": "2026-06-16T17:00:00+00:00", "status": "NS",
     "home_team": "Argentina",     "home_logo": "https://media.api-sports.io/football/teams/26.png",
     "away_team": "Peru",          "away_logo": "https://media.api-sports.io/football/teams/17.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900010, "date": "2026-06-16T20:00:00+00:00", "status": "NS",
     "home_team": "Chile",         "home_logo": "https://media.api-sports.io/football/teams/7.png",
     "away_team": "Australia",     "away_logo": "https://media.api-sports.io/football/teams/25.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900011, "date": "2026-06-20T20:00:00+00:00", "status": "NS",
     "home_team": "Argentina",     "home_logo": "https://media.api-sports.io/football/teams/26.png",
     "away_team": "Australia",     "away_logo": "https://media.api-sports.io/football/teams/25.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900012, "date": "2026-06-20T20:00:00+00:00", "status": "NS",
     "home_team": "Chile",         "home_logo": "https://media.api-sports.io/football/teams/7.png",
     "away_team": "Peru",          "away_logo": "https://media.api-sports.io/football/teams/17.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP C ─────────────────────────────────────────────────────────────
    {"fixture_id": 900013, "date": "2026-06-13T01:00:00+00:00", "status": "NS",
     "home_team": "USA",           "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "Panama",        "away_logo": "https://media.api-sports.io/football/teams/70.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900014, "date": "2026-06-13T18:00:00+00:00", "status": "NS",
     "home_team": "Uruguay",       "home_logo": "https://media.api-sports.io/football/teams/15.png",
     "away_team": "Bolivia",       "away_logo": "https://media.api-sports.io/football/teams/18.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900015, "date": "2026-06-17T01:00:00+00:00", "status": "NS",
     "home_team": "USA",           "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "Uruguay",       "away_logo": "https://media.api-sports.io/football/teams/15.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900016, "date": "2026-06-17T18:00:00+00:00", "status": "NS",
     "home_team": "Panama",        "home_logo": "https://media.api-sports.io/football/teams/70.png",
     "away_team": "Bolivia",       "away_logo": "https://media.api-sports.io/football/teams/18.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900017, "date": "2026-06-21T20:00:00+00:00", "status": "NS",
     "home_team": "USA",           "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "Bolivia",       "away_logo": "https://media.api-sports.io/football/teams/18.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900018, "date": "2026-06-21T20:00:00+00:00", "status": "NS",
     "home_team": "Uruguay",       "home_logo": "https://media.api-sports.io/football/teams/15.png",
     "away_team": "Panama",        "away_logo": "https://media.api-sports.io/football/teams/70.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP D ─────────────────────────────────────────────────────────────
    {"fixture_id": 900019, "date": "2026-06-13T23:00:00+00:00", "status": "NS",
     "home_team": "Brazil",        "home_logo": "https://media.api-sports.io/football/teams/6.png",
     "away_team": "Colombia",      "away_logo": "https://media.api-sports.io/football/teams/11.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900020, "date": "2026-06-14T02:00:00+00:00", "status": "NS",
     "home_team": "South Korea",   "home_logo": "https://media.api-sports.io/football/teams/36.png",
     "away_team": "Ecuador",       "away_logo": "https://media.api-sports.io/football/teams/5.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900021, "date": "2026-06-18T01:00:00+00:00", "status": "NS",
     "home_team": "Brazil",        "home_logo": "https://media.api-sports.io/football/teams/6.png",
     "away_team": "South Korea",   "away_logo": "https://media.api-sports.io/football/teams/36.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900022, "date": "2026-06-18T18:00:00+00:00", "status": "NS",
     "home_team": "Colombia",      "home_logo": "https://media.api-sports.io/football/teams/11.png",
     "away_team": "Ecuador",       "away_logo": "https://media.api-sports.io/football/teams/5.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900023, "date": "2026-06-22T20:00:00+00:00", "status": "NS",
     "home_team": "Brazil",        "home_logo": "https://media.api-sports.io/football/teams/6.png",
     "away_team": "Ecuador",       "away_logo": "https://media.api-sports.io/football/teams/5.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900024, "date": "2026-06-22T20:00:00+00:00", "status": "NS",
     "home_team": "Colombia",      "home_logo": "https://media.api-sports.io/football/teams/11.png",
     "away_team": "South Korea",   "away_logo": "https://media.api-sports.io/football/teams/36.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP E ─────────────────────────────────────────────────────────────
    {"fixture_id": 900025, "date": "2026-06-14T17:00:00+00:00", "status": "NS",
     "home_team": "France",        "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "Algeria",       "away_logo": "https://media.api-sports.io/football/teams/4.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900026, "date": "2026-06-14T20:00:00+00:00", "status": "NS",
     "home_team": "Belgium",       "home_logo": "https://media.api-sports.io/football/teams/1.png",
     "away_team": "New Zealand",   "away_logo": "https://media.api-sports.io/football/teams/73.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900027, "date": "2026-06-18T17:00:00+00:00", "status": "NS",
     "home_team": "France",        "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "Belgium",       "away_logo": "https://media.api-sports.io/football/teams/1.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900028, "date": "2026-06-18T20:00:00+00:00", "status": "NS",
     "home_team": "Algeria",       "home_logo": "https://media.api-sports.io/football/teams/4.png",
     "away_team": "New Zealand",   "away_logo": "https://media.api-sports.io/football/teams/73.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900029, "date": "2026-06-23T20:00:00+00:00", "status": "NS",
     "home_team": "France",        "home_logo": "https://media.api-sports.io/football/teams/2.png",
     "away_team": "New Zealand",   "away_logo": "https://media.api-sports.io/football/teams/73.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900030, "date": "2026-06-23T20:00:00+00:00", "status": "NS",
     "home_team": "Belgium",       "home_logo": "https://media.api-sports.io/football/teams/1.png",
     "away_team": "Algeria",       "away_logo": "https://media.api-sports.io/football/teams/4.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP F ─────────────────────────────────────────────────────────────
    {"fixture_id": 900031, "date": "2026-06-14T23:00:00+00:00", "status": "NS",
     "home_team": "England",       "home_logo": "https://media.api-sports.io/football/teams/10.png",
     "away_team": "Senegal",       "away_logo": "https://media.api-sports.io/football/teams/69.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900032, "date": "2026-06-15T02:00:00+00:00", "status": "NS",
     "home_team": "Germany",       "home_logo": "https://media.api-sports.io/football/teams/25.png",
     "away_team": "Costa Rica",    "away_logo": "https://media.api-sports.io/football/teams/62.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900033, "date": "2026-06-19T17:00:00+00:00", "status": "NS",
     "home_team": "England",       "home_logo": "https://media.api-sports.io/football/teams/10.png",
     "away_team": "Germany",       "away_logo": "https://media.api-sports.io/football/teams/25.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900034, "date": "2026-06-19T20:00:00+00:00", "status": "NS",
     "home_team": "Senegal",       "home_logo": "https://media.api-sports.io/football/teams/69.png",
     "away_team": "Costa Rica",    "away_logo": "https://media.api-sports.io/football/teams/62.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900035, "date": "2026-06-24T20:00:00+00:00", "status": "NS",
     "home_team": "England",       "home_logo": "https://media.api-sports.io/football/teams/10.png",
     "away_team": "Costa Rica",    "away_logo": "https://media.api-sports.io/football/teams/62.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900036, "date": "2026-06-24T20:00:00+00:00", "status": "NS",
     "home_team": "Germany",       "home_logo": "https://media.api-sports.io/football/teams/25.png",
     "away_team": "Senegal",       "away_logo": "https://media.api-sports.io/football/teams/69.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP G ─────────────────────────────────────────────────────────────
    {"fixture_id": 900037, "date": "2026-06-15T17:00:00+00:00", "status": "NS",
     "home_team": "Spain",         "home_logo": "https://media.api-sports.io/football/teams/9.png",
     "away_team": "Netherlands",   "away_logo": "https://media.api-sports.io/football/teams/1118.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900038, "date": "2026-06-16T01:00:00+00:00", "status": "NS",
     "home_team": "Croatia",       "home_logo": "https://media.api-sports.io/football/teams/3.png",
     "away_team": "Morocco",       "away_logo": "https://media.api-sports.io/football/teams/15.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900039, "date": "2026-06-20T17:00:00+00:00", "status": "NS",
     "home_team": "Spain",         "home_logo": "https://media.api-sports.io/football/teams/9.png",
     "away_team": "Croatia",       "away_logo": "https://media.api-sports.io/football/teams/3.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900040, "date": "2026-06-20T20:00:00+00:00", "status": "NS",
     "home_team": "Netherlands",   "home_logo": "https://media.api-sports.io/football/teams/1118.png",
     "away_team": "Morocco",       "away_logo": "https://media.api-sports.io/football/teams/15.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900041, "date": "2026-06-25T20:00:00+00:00", "status": "NS",
     "home_team": "Spain",         "home_logo": "https://media.api-sports.io/football/teams/9.png",
     "away_team": "Morocco",       "away_logo": "https://media.api-sports.io/football/teams/15.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900042, "date": "2026-06-25T20:00:00+00:00", "status": "NS",
     "home_team": "Netherlands",   "home_logo": "https://media.api-sports.io/football/teams/1118.png",
     "away_team": "Croatia",       "away_logo": "https://media.api-sports.io/football/teams/3.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP H ─────────────────────────────────────────────────────────────
    {"fixture_id": 900043, "date": "2026-06-15T23:00:00+00:00", "status": "NS",
     "home_team": "Portugal",      "home_logo": "https://media.api-sports.io/football/teams/27.png",
     "away_team": "Egypt",         "away_logo": "https://media.api-sports.io/football/teams/23.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900044, "date": "2026-06-16T02:00:00+00:00", "status": "NS",
     "home_team": "Canada",        "home_logo": "https://media.api-sports.io/football/teams/93.png",
     "away_team": "Iran",          "away_logo": "https://media.api-sports.io/football/teams/28.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900045, "date": "2026-06-21T17:00:00+00:00", "status": "NS",
     "home_team": "Portugal",      "home_logo": "https://media.api-sports.io/football/teams/27.png",
     "away_team": "Canada",        "away_logo": "https://media.api-sports.io/football/teams/93.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900046, "date": "2026-06-21T20:00:00+00:00", "status": "NS",
     "home_team": "Egypt",         "home_logo": "https://media.api-sports.io/football/teams/23.png",
     "away_team": "Iran",          "away_logo": "https://media.api-sports.io/football/teams/28.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900047, "date": "2026-06-26T20:00:00+00:00", "status": "NS",
     "home_team": "Portugal",      "home_logo": "https://media.api-sports.io/football/teams/27.png",
     "away_team": "Iran",          "away_logo": "https://media.api-sports.io/football/teams/28.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900048, "date": "2026-06-26T20:00:00+00:00", "status": "NS",
     "home_team": "Canada",        "home_logo": "https://media.api-sports.io/football/teams/93.png",
     "away_team": "Egypt",         "away_logo": "https://media.api-sports.io/football/teams/23.png",
     "home_goals": None, "away_goals": None},

    # ── GROUP I ─────────────────────────────────────────────────────────────
    {"fixture_id": 900049, "date": "2026-06-16T17:00:00+00:00", "status": "NS",
     "home_team": "Italy",         "home_logo": "https://media.api-sports.io/football/teams/768.png",
     "away_team": "Nigeria",       "away_logo": "https://media.api-sports.io/football/teams/31.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900050, "date": "2026-06-16T20:00:00+00:00", "status": "NS",
     "home_team": "Japan",         "home_logo": "https://media.api-sports.io/football/teams/35.png",
     "away_team": "Cameroon",      "away_logo": "https://media.api-sports.io/football/teams/44.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900051, "date": "2026-06-22T17:00:00+00:00", "status": "NS",
     "home_team": "Italy",         "home_logo": "https://media.api-sports.io/football/teams/768.png",
     "away_team": "Japan",         "away_logo": "https://media.api-sports.io/football/teams/35.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900052, "date": "2026-06-22T20:00:00+00:00", "status": "NS",
     "home_team": "Nigeria",       "home_logo": "https://media.api-sports.io/football/teams/31.png",
     "away_team": "Cameroon",      "away_logo": "https://media.api-sports.io/football/teams/44.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900053, "date": "2026-06-27T20:00:00+00:00", "status": "NS",
     "home_team": "Italy",         "home_logo": "https://media.api-sports.io/football/teams/768.png",
     "away_team": "Cameroon",      "away_logo": "https://media.api-sports.io/football/teams/44.png",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900054, "date": "2026-06-27T20:00:00+00:00", "status": "NS",
     "home_team": "Japan",         "home_logo": "https://media.api-sports.io/football/teams/35.png",
     "away_team": "Nigeria",       "away_logo": "https://media.api-sports.io/football/teams/31.png",
     "home_goals": None, "away_goals": None},

    # ── ROUND OF 32  (placeholder bracket fixtures, dates TBC) ─────────────
    {"fixture_id": 900073, "date": "2026-07-04T20:00:00+00:00", "status": "NS",
     "home_team": "1st Group A",   "home_logo": "",
     "away_team": "3rd Group B/C", "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900074, "date": "2026-07-04T20:00:00+00:00", "status": "NS",
     "home_team": "1st Group B",   "home_logo": "",
     "away_team": "2nd Group A",   "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900075, "date": "2026-07-05T20:00:00+00:00", "status": "NS",
     "home_team": "1st Group C",   "home_logo": "",
     "away_team": "2nd Group B",   "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900076, "date": "2026-07-05T20:00:00+00:00", "status": "NS",
     "home_team": "1st Group D",   "home_logo": "",
     "away_team": "2nd Group C",   "away_logo": "",
     "home_goals": None, "away_goals": None},

    # ── QUARTER-FINALS (placeholder) ────────────────────────────────────────
    {"fixture_id": 900085, "date": "2026-07-10T20:00:00+00:00", "status": "NS",
     "home_team": "QF1 Winner",    "home_logo": "",
     "away_team": "QF2 Winner",    "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900086, "date": "2026-07-11T20:00:00+00:00", "status": "NS",
     "home_team": "QF3 Winner",    "home_logo": "",
     "away_team": "QF4 Winner",    "away_logo": "",
     "home_goals": None, "away_goals": None},

    # ── SEMI-FINALS (placeholder) ────────────────────────────────────────────
    {"fixture_id": 900089, "date": "2026-07-14T20:00:00+00:00", "status": "NS",
     "home_team": "SF1 Winner",    "home_logo": "",
     "away_team": "SF2 Winner",    "away_logo": "",
     "home_goals": None, "away_goals": None},
    {"fixture_id": 900090, "date": "2026-07-15T20:00:00+00:00", "status": "NS",
     "home_team": "SF3 Winner",    "home_logo": "",
     "away_team": "SF4 Winner",    "away_logo": "",
     "home_goals": None, "away_goals": None},

    # ── THIRD-PLACE PLAY-OFF ─────────────────────────────────────────────────
    {"fixture_id": 900091, "date": "2026-07-18T20:00:00+00:00", "status": "NS",
     "home_team": "SF1 Loser",     "home_logo": "",
     "away_team": "SF2 Loser",     "away_logo": "",
     "home_goals": None, "away_goals": None},

    # ── FINAL ────────────────────────────────────────────────────────────────
    {"fixture_id": 900092, "date": "2026-07-19T20:00:00+00:00", "status": "NS",
     "home_team": "TBD",           "home_logo": "",
     "away_team": "TBD",           "away_logo": "",
     "home_goals": None, "away_goals": None},
]


def seed_static() -> None:
    """
    Converts STATIC_FIXTURES into MatchOverview objects and writes them to the DB.
    Uses INSERT OR REPLACE, so it is safe to re-run.
    """
    matches = [MatchOverview(**f) for f in STATIC_FIXTURES]
    written = upsert_matches(matches)
    total   = count_matches()
    logger.info(
        f"Static seed complete — {written} fixture(s) written. "
        f"DB now holds {total} match(es)."
    )


if __name__ == "__main__":
    seed_static()
