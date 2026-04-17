"use client";

import { useState } from "react";
import { Zap, Loader2 } from "lucide-react";
import { analyzeMatch, MatchInput } from "@/app/lib/api";
import { BettingRecommendation } from "@/app/lib/api";

interface MatchFormProps {
  /** Called when the API returns a result */
  onResult: (result: BettingRecommendation) => void;
  /** Called when the API call starts/ends so parent can show loading state */
  onLoading: (loading: boolean) => void;
  /** Called when the API returns an error */
  onError: (error: string | null) => void;
  /** Called with current team names so parent can display them in the ResultCard header */
  onTeamNames: (teamA: string, teamB: string) => void;
}

const FORM_OPTIONS = ["W", "D", "L"];

/**
 * MatchForm — captures all user input needed to call /analyze_match.
 * Renders team names, recent form pickers, decimal odds, and free-text context.
 */
export default function MatchForm({ onResult, onLoading, onError, onTeamNames }: MatchFormProps) {
  const [teamA, setTeamA] = useState("");
  const [teamB, setTeamB] = useState("");
  const [formA, setFormA] = useState(["W", "W", "W", "D", "W"]);
  const [formB, setFormB] = useState(["W", "D", "L", "W", "W"]);
  const [oddsA, setOddsA] = useState("2.10");
  const [oddsDraw, setOddsDraw] = useState("3.20");
  const [oddsB, setOddsB] = useState("3.50");
  const [context, setContext] = useState("");
  const [isLoading, setIsLoading] = useState(false);

  /**
   * Handles form submission — builds MatchInput and calls the API service layer.
   */
  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    onError(null);

    if (!teamA.trim() || !teamB.trim()) {
      onError("Please enter both team names.");
      return;
    }

    const payload: MatchInput = {
      team_a: teamA.trim(),
      team_b: teamB.trim(),
      team_a_recent_form: formA.join(" "),
      team_b_recent_form: formB.join(" "),
      odds_team_a: parseFloat(oddsA) || 2.0,
      odds_draw: parseFloat(oddsDraw) || 3.0,
      odds_team_b: parseFloat(oddsB) || 3.5,
      additional_context: context.trim(),
    };

    // Bubble team names up to the parent before async call
    onTeamNames(teamA.trim(), teamB.trim());

    setIsLoading(true);
    onLoading(true);

    try {
      const result = await analyzeMatch(payload);
      onResult(result);
    } catch (err: unknown) {
      const message = err instanceof Error ? err.message : "Unexpected error.";
      onError(message);
    } finally {
      setIsLoading(false);
      onLoading(false);
    }
  }

  /** Toggle one result in a 5-match form sequence */
  function cycleForm(
    idx: number,
    current: string[],
    setter: React.Dispatch<React.SetStateAction<string[]>>
  ) {
    const currentIdx = FORM_OPTIONS.indexOf(current[idx]);
    const next = FORM_OPTIONS[(currentIdx + 1) % FORM_OPTIONS.length];
    const updated = [...current];
    updated[idx] = next;
    setter(updated);
  }

  return (
    <form onSubmit={handleSubmit} noValidate>
      {/* ── Teams ─────────────────────────────────────── */}
      <p className="form-section-label">Teams</p>
      <div className="form-row">
        <div className="form-group">
          <label htmlFor="team-a" className="form-label">Team A</label>
          <input
            id="team-a"
            className="form-input"
            type="text"
            placeholder="e.g. Argentina"
            value={teamA}
            onChange={(e) => setTeamA(e.target.value)}
            required
          />
        </div>
        <div className="form-group">
          <label htmlFor="team-b" className="form-label">Team B</label>
          <input
            id="team-b"
            className="form-input"
            type="text"
            placeholder="e.g. France"
            value={teamB}
            onChange={(e) => setTeamB(e.target.value)}
            required
          />
        </div>
      </div>

      <div className="form-divider" />

      {/* ── Recent Form ───────────────────────────────── */}
      <p className="form-section-label">Recent Form (last 5 matches — click to toggle)</p>
      <div className="form-row" style={{ marginBottom: "20px" }}>
        <FormBuilder
          label={teamA || "Team A"}
          form={formA}
          onToggle={(i) => cycleForm(i, formA, setFormA)}
        />
        <FormBuilder
          label={teamB || "Team B"}
          form={formB}
          onToggle={(i) => cycleForm(i, formB, setFormB)}
        />
      </div>

      <div className="form-divider" />

      {/* ── Odds ──────────────────────────────────────── */}
      <p className="form-section-label">Decimal Odds</p>
      <div className="odds-row" style={{ marginBottom: "20px" }}>
        <div className="odds-input-wrap">
          <span className="odds-label">{teamA || "Team A"}</span>
          <input
            id="odds-a"
            className="form-input odds"
            type="number"
            step="0.01"
            min="1.01"
            value={oddsA}
            onChange={(e) => setOddsA(e.target.value)}
          />
        </div>
        <div className="odds-input-wrap">
          <span className="odds-label">Draw</span>
          <input
            id="odds-draw"
            className="form-input odds"
            type="number"
            step="0.01"
            min="1.01"
            value={oddsDraw}
            onChange={(e) => setOddsDraw(e.target.value)}
          />
        </div>
        <div className="odds-input-wrap">
          <span className="odds-label">{teamB || "Team B"}</span>
          <input
            id="odds-b"
            className="form-input odds"
            type="number"
            step="0.01"
            min="1.01"
            value={oddsB}
            onChange={(e) => setOddsB(e.target.value)}
          />
        </div>
      </div>

      <div className="form-divider" />

      {/* ── Context ───────────────────────────────────── */}
      <div className="form-group">
        <label htmlFor="context" className="form-label">Additional Context (optional)</label>
        <textarea
          id="context"
          className="form-textarea"
          placeholder="Injuries, suspensions, weather, rivalry history, home advantage…"
          value={context}
          onChange={(e) => setContext(e.target.value)}
        />
      </div>

      {/* ── Submit ────────────────────────────────────── */}
      <button
        id="analyze-btn"
        type="submit"
        className="btn-analyze"
        disabled={isLoading}
        aria-label="Analyze match with AI"
      >
        {isLoading ? (
          <>
            <div className="spinner" />
            Analyzing with AI…
          </>
        ) : (
          <>
            <Zap size={16} />
            Analyze Match
          </>
        )}
      </button>
    </form>
  );
}

/* ── Form Builder sub-component ──────────────────────────── */
interface FormBuilderProps {
  label: string;
  form: string[];
  onToggle: (idx: number) => void;
}

function FormBuilder({ label, form, onToggle }: FormBuilderProps) {
  const colorMap: Record<string, { bg: string; color: string }> = {
    W: { bg: "var(--accent-primary-dim)", color: "var(--accent-primary)" },
    D: { bg: "rgba(251, 189, 65, 0.15)", color: "var(--accent-gold)" },
    L: { bg: "rgba(252, 121, 129, 0.15)", color: "var(--accent-red)" },
  };

  return (
    <div>
      <span className="form-label" style={{ display: "block", marginBottom: "10px" }}>
        {label}
      </span>
      <div style={{ display: "flex", gap: "6px" }}>
        {form.map((result, i) => (
          <button
            key={i}
            type="button"
            onClick={() => onToggle(i)}
            title={`Click to toggle match ${i + 1}`}
            style={{
              flex: 1,
              padding: "8px 0",
              border: `1px solid ${colorMap[result].color}40`,
              borderRadius: "6px",
              background: colorMap[result].bg,
              color: colorMap[result].color,
              fontWeight: 700,
              fontSize: "0.85rem",
              cursor: "pointer",
              transition: "all 0.15s ease",
            }}
          >
            {result}
          </button>
        ))}
      </div>
    </div>
  );
}
