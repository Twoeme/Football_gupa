"""
database.py — SQLite persistence layer for World Cup 2026 matches.
Creates the DB + table on first import, exposes insert and query helpers.
"""
import sqlite3
import logging
from pathlib import Path
from contextlib import contextmanager
from models.schemas import MatchOverview

logger = logging.getLogger(__name__)

DB_PATH = Path("world_cup.db")


def get_connection() -> sqlite3.Connection:
    """Open a connection with row_factory so columns are accessible by name."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@contextmanager
def managed_connection():
    """Context manager that commits on success and rolls back on error."""
    conn = get_connection()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    """Create the matches table if it does not already exist."""
    with managed_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS matches (
                fixture_id  INTEGER PRIMARY KEY,
                date        TEXT NOT NULL,
                status      TEXT NOT NULL,
                home_team   TEXT NOT NULL,
                home_logo   TEXT,
                away_team   TEXT NOT NULL,
                away_logo   TEXT,
                home_goals  INTEGER,
                away_goals  INTEGER
            )
        """)
    logger.info(f"Database initialised at {DB_PATH}")


def upsert_matches(matches: list[MatchOverview]) -> int:
    """
    Insert or replace a list of MatchOverview records into the DB.
    Returns the number of rows written.

    Uses INSERT OR REPLACE so re-running the seed always stays up to date.
    """
    with managed_connection() as conn:
        conn.executemany(
            """
            INSERT OR REPLACE INTO matches
                (fixture_id, date, status, home_team, home_logo,
                 away_team,  away_logo, home_goals, away_goals)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                (
                    m.fixture_id, m.date, m.status,
                    m.home_team, m.home_logo,
                    m.away_team, m.away_logo,
                    m.home_goals, m.away_goals,
                )
                for m in matches
            ],
        )
    logger.info(f"Upserted {len(matches)} matches into the database.")
    return len(matches)


def get_all_matches() -> list[MatchOverview]:
    """
    Return every match stored in the DB ordered by date ascending.
    Returns an empty list if the table has no rows.
    """
    conn = get_connection()
    try:
        rows = conn.execute(
            "SELECT * FROM matches ORDER BY date ASC"
        ).fetchall()
    finally:
        conn.close()

    return [
        MatchOverview(
            fixture_id=row["fixture_id"],
            date=row["date"],
            status=row["status"],
            home_team=row["home_team"],
            home_logo=row["home_logo"] or "",
            away_team=row["away_team"],
            away_logo=row["away_logo"] or "",
            home_goals=row["home_goals"],
            away_goals=row["away_goals"],
        )
        for row in rows
    ]


def count_matches() -> int:
    """Return the total number of matches stored in the DB."""
    conn = get_connection()
    try:
        result = conn.execute("SELECT COUNT(*) FROM matches").fetchone()
        return result[0]
    finally:
        conn.close()


# Initialise the schema as soon as the module is imported
init_db()
