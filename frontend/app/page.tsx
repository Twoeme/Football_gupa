"use client";

import { useState } from "react";
import { Activity, FileEdit, Calendar } from "lucide-react";
import MatchForm from "@/app/components/MatchForm";
import ResultCard from "@/app/components/ResultCard";
import MatchesViewer from "@/app/components/MatchesViewer";
import { BettingRecommendation } from "@/app/lib/api";
// BettingRecommendation is used as the state type for `result`

/**
 * Home page — assembles the Navbar, Hero, main grid (form + result card), and Footer.
 * State for the AI result, loading, and errors is managed here and passed down as props.
 */
export default function Home() {
  const [result, setResult] = useState<BettingRecommendation | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Track team names for display in the ResultCard VS header
  const [teamA, setTeamA] = useState("");
  const [teamB, setTeamB] = useState("");
  // Predictor vs Matches viewer
  const [activeTab, setActiveTab] = useState<"predictor" | "matches">("predictor");

  return (
    <div className="page-wrapper">
      {/* ── Navbar ──────────────────────────────────── */}
      <nav className="navbar" role="navigation" aria-label="Main navigation">
        <div className="container navbar-inner">
          <a href="/" className="navbar-logo" aria-label="Football Gupa home">
            <span className="logo-icon">⚽</span>
            Football<span className="logo-dot">Gupa</span>
          </a>
          <span className="navbar-badge">🏆 World Cup 2026</span>
        </div>
      </nav>

      {/* ── Hero ────────────────────────────────────── */}
      <header className="hero">
        <div className="container">
          <div className="hero-label">
            <Activity size={12} />
            AI-Powered Analysis
          </div>
          <h1 className="hero-title">
            Your <span className="highlight">World Cup 2026</span>
            <br />Betting Assistant
          </h1>
          <p className="hero-subtitle">
            Enter match details, recent form, and odds. Our local AI model (via Ollama)
            analyzes the data and returns a structured betting recommendation with full reasoning.
          </p>

          <div className="stats-bar">
            <div className="stat-item">
              <span className="stat-value">48</span>
              <span className="stat-label">Group Stage Matches</span>
            </div>
            <div className="stat-item">
              <span className="stat-value">32</span>
              <span className="stat-label">Teams</span>
            </div>
            <div className="stat-item">
              <span className="stat-value">3</span>
              <span className="stat-label">Host Countries</span>
            </div>
            <div className="stat-item">
              <span className="stat-value">AI</span>
              <span className="stat-label">Local Ollama Model</span>
            </div>
          </div>

          <div style={{ display: 'flex', gap: '12px', marginTop: '32px', justifyContent: 'center' }}>
            <button 
              onClick={() => setActiveTab("predictor")}
              style={{
                padding: '10px 20px', 
                borderRadius: 'var(--radius-md)', 
                background: activeTab === 'predictor' ? 'var(--accent-primary)' : 'var(--bg-card)', 
                border: activeTab === 'predictor' ? '1px solid var(--accent-primary)' : '1px solid var(--border)', 
                color: activeTab === 'predictor' ? '#ffffff' : 'var(--text-secondary)',
                fontWeight: 600,
                cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px', transition: 'all 0.2s',
                boxShadow: activeTab === 'predictor' ? 'var(--shadow-hover)' : 'var(--shadow-card)',
                transform: activeTab === 'predictor' ? 'rotateZ(-2deg) translateY(-2px)' : 'none'
              }}
            >
              <Activity size={16} /> Betting Predictor
            </button>
            <button 
              onClick={() => setActiveTab("matches")}
              style={{
                padding: '10px 20px', 
                borderRadius: 'var(--radius-md)', 
                background: activeTab === 'matches' ? 'var(--accent-primary)' : 'var(--bg-card)', 
                border: activeTab === 'matches' ? '1px solid var(--accent-primary)' : '1px solid var(--border)', 
                color: activeTab === 'matches' ? '#ffffff' : 'var(--text-secondary)',
                fontWeight: 600,
                cursor: 'pointer', display: 'flex', alignItems: 'center', gap: '8px', transition: 'all 0.2s',
                boxShadow: activeTab === 'matches' ? 'var(--shadow-hover)' : 'var(--shadow-card)',
                transform: activeTab === 'matches' ? 'rotateZ(-2deg) translateY(-2px)' : 'none'
              }}
            >
              <Calendar size={16} /> Explore Matches
            </button>
          </div>
        </div>
      </header>

      {/* ── Main Grid ───────────────────────────────── */}
      <main>
        <div className="container" style={{ paddingBottom: '40px' }}>
          {activeTab === "predictor" ? (
            <div className="main-grid">

              {/* Left — Input Form */}
              <div className="card">
              <div className="card-header">
                <div className="card-icon">
                  <FileEdit size={18} />
                </div>
                <div>
                  <div className="card-title">Match Details</div>
                  <div className="card-subtitle">Enter team info, recent form, and odds</div>
                </div>
              </div>

              {/* MatchForm manages its own input state; callbacks bubble results up */}
              <MatchForm
                onResult={setResult}
                onLoading={setIsLoading}
                onError={setError}
                onTeamNames={(a, b) => { setTeamA(a); setTeamB(b); }}
              />
            </div>

            {/* Right — AI Result */}
            <div className="card">
              <div className="card-header">
                <div className="card-icon">
                  <Activity size={18} />
                </div>
                <div>
                  <div className="card-title">AI Recommendation</div>
                  <div className="card-subtitle">
                    {result
                      ? "Analysis complete"
                      : isLoading
                      ? "Running analysis…"
                      : "Awaiting match data"}
                  </div>
                </div>
              </div>

              <ResultCard
                result={result}
                isLoading={isLoading}
                error={error}
                teamA={teamA}
                teamB={teamB}
              />
            </div>

            </div>
          ) : (
            <MatchesViewer />
          )}
        </div>
      </main>

      {/* ── Footer ──────────────────────────────────── */}
      <footer className="footer">
        <div className="container footer-inner">
          <span className="footer-text">
            ⚽ FootballGupa · Built with Next.js 14 + FastAPI + Ollama
          </span>
          <span className="footer-disclaimer">
            For educational purposes only. Bet responsibly.
          </span>
        </div>
      </footer>
    </div>
  );
}


