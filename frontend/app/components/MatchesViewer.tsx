import { useEffect, useState } from "react";
import { fetchMatches, MatchOverview } from "@/app/lib/api";

export default function MatchesViewer() {
  const [matches, setMatches] = useState<MatchOverview[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    async function loadMatches() {
      try {
        const response = await fetchMatches();
        setMatches(response.matches);
      } catch (err: any) {
        setError(err.message || "Failed to fetch matches");
      } finally {
        setIsLoading(false);
      }
    }
    loadMatches();
  }, []);

  if (isLoading) {
    return <div style={{ padding: '2rem', textAlign: 'center', color: '#888' }}>Loading World Cup schedule...</div>;
  }
  
  if (error) {
    return <div style={{ padding: '2rem', textAlign: 'center', color: '#ff4444' }}>Error: {error}</div>;
  }

  if (matches.length === 0) {
    return <div style={{ padding: '2rem', textAlign: 'center', color: '#888' }}>No matches found.</div>;
  }

  return (
    <div className="matches-grid">
      {matches.map((match) => (
        <div key={match.fixture_id} className="match-card">
          <div className="match-date">{new Date(match.date).toLocaleDateString()} - {new Date(match.date).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit'})}</div>
          <div className="match-teams">
            <div className="team">
              {match.home_logo && <img src={match.home_logo} alt={match.home_team} className="team-logo" />}
              <span>{match.home_team}</span>
              <strong>{match.home_goals !== null ? match.home_goals : '-'}</strong>
            </div>
            <div className="team">
              {match.away_logo && <img src={match.away_logo} alt={match.away_team} className="team-logo" />}
              <span>{match.away_team}</span>
              <strong>{match.away_goals !== null ? match.away_goals : '-'}</strong>
            </div>
          </div>
          <div className="match-status">{match.status === 'NS' ? 'Not Started' : match.status}</div>
        </div>
      ))}
      <style jsx>{`
        .matches-grid {
          display: grid;
          gap: 16px;
          grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
          margin-top: 20px;
        }
        .match-card {
          background: var(--bg-card);
          border: 1px solid var(--border);
          border-radius: var(--radius-md);
          padding: 16px;
          transition: all 0.2s ease;
          box-shadow: var(--shadow-card);
        }
        .match-card:hover {
          transform: translateY(-2px);
          border-color: var(--accent-primary);
          box-shadow: var(--shadow-hover);
        }
        .match-date {
          font-size: 0.8rem;
          color: var(--text-muted);
          font-weight: 600;
          margin-bottom: 12px;
          border-bottom: 1px dashed var(--border);
          padding-bottom: 8px;
        }
        .match-teams {
          display: flex;
          flex-direction: column;
          gap: 12px;
        }
        .team {
          display: flex;
          align-items: center;
          gap: 12px;
        }
        .team span {
          flex: 1;
          font-weight: 600;
          color: var(--text-primary);
        }
        .team strong {
          font-size: 1.1rem;
          background: var(--bg-secondary);
          border: 1px solid var(--border);
          color: var(--accent-primary);
          padding: 4px 8px;
          border-radius: 6px;
          min-width: 32px;
          text-align: center;
        }
        .team-logo {
          width: 24px;
          height: 24px;
          object-fit: contain;
        }
        .match-status {
          margin-top: 16px;
          font-size: 0.75rem;
          font-weight: 700;
          text-align: right;
          color: var(--accent-navy);
          text-transform: uppercase;
          letter-spacing: 1.08px;
        }
      `}</style>
    </div>
  );
}
