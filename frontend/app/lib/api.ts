/**
 * api.ts — Service layer for all calls to the Football_gupa FastAPI backend.
 * Keep all fetch logic here, never inside components.
 */

export interface MatchInput {
  /** Name of the first team */
  team_a: string;
  /** Name of the second team */
  team_b: string;
  /** Recent form of team A, e.g. "W W D L W" */
  team_a_recent_form: string;
  /** Recent form of team B, e.g. "L W W W D" */
  team_b_recent_form: string;
  /** Decimal odds for team A to win */
  odds_team_a: number;
  /** Decimal odds for a draw */
  odds_draw: number;
  /** Decimal odds for team B to win */
  odds_team_b: number;
  /** Optional context: injuries, weather, referee, etc. */
  additional_context: string;
}

export interface BettingRecommendation {
  /** The specific bet recommended, e.g. "Team A to Win" */
  recommended_bet: string;
  /** Confidence score from 0 to 100 */
  confidence_score: number;
  /** Detailed explanation for the recommendation */
  reasoning: string;
}

const API_BASE =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

/**
 * Calls POST /analyze_match on the FastAPI backend and returns a BettingRecommendation.
 *
 * @param match - The full match context including teams, form, and odds.
 * @returns A structured betting recommendation from the local AI model.
 * @throws Error if the network request fails or the API returns a non-OK status.
 */
export async function analyzeMatch(
  match: MatchInput
): Promise<BettingRecommendation> {
  const response = await fetch(`${API_BASE}/analyze_match`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(match),
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`API Error ${response.status}: ${detail}`);
  }

  return response.json() as Promise<BettingRecommendation>;
}

export interface MatchOverview {
  fixture_id: number;
  date: string;
  status: string;
  home_team: string;
  home_logo: string;
  away_team: string;
  away_logo: string;
  home_goals: number | null;
  away_goals: number | null;
}

export interface MatchesResponse {
  matches: MatchOverview[];
}

export async function fetchMatches(): Promise<MatchesResponse> {
  const response = await fetch(`${API_BASE}/matches`);
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(`API Error ${response.status}: ${detail}`);
  }
  return response.json() as Promise<MatchesResponse>;
}
