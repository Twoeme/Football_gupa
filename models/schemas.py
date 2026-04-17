from pydantic import BaseModel, Field

class MatchInput(BaseModel):
    team_a: str = Field(..., description="Name of the first team")
    team_b: str = Field(..., description="Name of the second team")
    team_a_recent_form: str = Field(..., description="Recent form of team A (e.g., 'W D W L W')")
    team_b_recent_form: str = Field(..., description="Recent form of team B (e.g., 'L L D W W')")
    odds_team_a: float = Field(..., description="Betting odds for team A to win")
    odds_draw: float = Field(..., description="Betting odds for a draw")
    odds_team_b: float = Field(..., description="Betting odds for team B to win")
    additional_context: str = Field("", description="Injuries, weather, or other context")

class BettingRecommendation(BaseModel):
    recommended_bet: str = Field(..., description="The specific bet recommended (e.g., 'Team A to Win', 'Over 2.5 Goals')")
    confidence_score: float = Field(..., description="Confidence score out of 100")
    reasoning: str = Field(..., description="Detailed explanation of why this bet is recommended")

class MatchOverview(BaseModel):
    fixture_id: int = Field(..., description="Unique identifier for the fixture")
    date: str = Field(..., description="Date and time of the match (ISO 8601)")
    status: str = Field(..., description="Short status, e.g., 'NS' (Not Started), 'FT' (Full Time)")
    home_team: str = Field(..., description="Name of the home team")
    home_logo: str = Field(..., description="URL to the home team's logo")
    away_team: str = Field(..., description="Name of the away team")
    away_logo: str = Field(..., description="URL to the away team's logo")
    home_goals: int | None = Field(None, description="Goals scored by the home team")
    away_goals: int | None = Field(None, description="Goals scored by the away team")

class MatchesResponse(BaseModel):
    matches: list[MatchOverview] = Field(..., description="List of world cup matches")
