"use client";

import { useEffect, useRef } from "react";
import { BrainCircuit, CheckCircle2, AlertCircle } from "lucide-react";
import { BettingRecommendation } from "@/app/lib/api";

interface ResultCardProps {
  /** The AI-generated betting recommendation to display */
  result: BettingRecommendation | null;
  /** Whether the API call is in progress */
  isLoading: boolean;
  /** Error message to display if the API call failed */
  error: string | null;
  /** The team names for display in the VS header */
  teamA: string;
  teamB: string;
}

/**
 * ResultCard — displays the AI betting recommendation returned by the backend.
 * Shows an animated confidence bar, the recommended bet chip, and the full reasoning.
 */
export default function ResultCard({
  result,
  isLoading,
  error,
  teamA,
  teamB,
}: ResultCardProps) {
  const barRef = useRef<HTMLDivElement>(null);

  /** Animate the confidence bar width whenever the result changes */
  useEffect(() => {
    if (barRef.current && result) {
      barRef.current.style.width = "0%";
      // Small delay so CSS transition triggers after the render
      const t = setTimeout(() => {
        if (barRef.current) {
          barRef.current.style.width = `${result.confidence_score}%`;
        }
      }, 80);
      return () => clearTimeout(t);
    }
  }, [result]);

  /* ── Loading ───────────────────────────────────────── */
  if (isLoading) {
    return (
      <div className="result-empty">
        <div
          style={{
            width: 56,
            height: 56,
            border: "3px solid var(--border)",
            borderTop: "3px solid var(--accent-green)",
            borderRadius: "50%",
            animation: "spin 0.8s linear infinite",
          }}
        />
        <p className="result-empty-text">
          AI is analyzing the match…<br />This may take a few seconds.
        </p>
      </div>
    );
  }

  /* ── Error ─────────────────────────────────────────── */
  if (error) {
    return (
      <div style={{ padding: "8px 0" }}>
        <div className="error-box">
          <AlertCircle size={18} />
          <span>{error}</span>
        </div>
        <p
          style={{
            marginTop: 12,
            fontSize: "0.8rem",
            color: "var(--text-muted)",
            lineHeight: 1.6,
          }}
        >
          Make sure the FastAPI backend is running at{" "}
          <code
            style={{
              background: "var(--bg-input)",
              padding: "1px 6px",
              borderRadius: 4,
              color: "var(--accent-green)",
            }}
          >
            localhost:8000
          </code>{" "}
          and Ollama is active.
        </p>
      </div>
    );
  }

  /* ── Empty state ───────────────────────────────────── */
  if (!result) {
    return (
      <div className="result-empty">
        <div className="result-empty-icon">⚽</div>
        <p className="result-empty-text">
          Fill in the match details and click{" "}
          <strong style={{ color: "var(--accent-green)" }}>Analyze Match</strong> to get
          your AI-powered betting recommendation.
        </p>
      </div>
    );
  }

  /* ── Result ────────────────────────────────────────── */
  const confidenceColor =
    result.confidence_score >= 70
      ? "var(--accent-green)"
      : result.confidence_score >= 45
      ? "var(--accent-gold)"
      : "var(--accent-red)";

  return (
    <div className="fade-in-up">
      {/* VS header */}
      {teamA && teamB && (
        <div className="match-vs">
          <span className="match-team">{teamA}</span>
          <span className="match-vs-badge">VS</span>
          <span className="match-team">{teamB}</span>
        </div>
      )}

      {/* Recommended bet chip */}
      <div className="bet-chip glow-pulse">
        <CheckCircle2 size={16} />
        {result.recommended_bet}
      </div>

      {/* Confidence meter */}
      <div className="confidence-section">
        <div className="confidence-header">
          <span className="confidence-label">AI Confidence</span>
          <span
            className="confidence-value"
            style={{ color: confidenceColor }}
          >
            {result.confidence_score.toFixed(1)}%
          </span>
        </div>
        <div className="confidence-bar-bg">
          <div
            ref={barRef}
            className="confidence-bar-fill"
            style={{
              width: "0%",
              background: `linear-gradient(90deg, ${confidenceColor} 0%, var(--accent-blue) 100%)`,
            }}
            role="progressbar"
            aria-valuenow={result.confidence_score}
            aria-valuemin={0}
            aria-valuemax={100}
          />
        </div>
      </div>

      {/* Reasoning */}
      <div className="reasoning-box">
        <div className="reasoning-title">
          <BrainCircuit size={13} />
          AI Reasoning
        </div>
        <p className="reasoning-text">{result.reasoning}</p>
      </div>
    </div>
  );
}
