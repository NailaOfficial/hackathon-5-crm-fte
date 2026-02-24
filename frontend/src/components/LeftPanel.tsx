'use client';

interface LeftPanelProps {
  onBack?: () => void;
  showBack?: boolean;
  lang?: string;
}

export default function LeftPanel({ onBack, showBack = false }: LeftPanelProps) {
  return (
    <div className="left-panel">
      {showBack && (
        <button className="back-btn" onClick={onBack}>
          ← Back
        </button>
      )}

      {/* Brand */}
      <div className="brand-row">
        <span className="brand-icon">🏭</span>
        <div className="brand-name">Tech<span>Corp</span></div>
      </div>

      {/* AI Bot Status */}
      <div className="ai-bot-section">
        <div className="ai-bot-row">
          <span className="ai-bot-icon">🤖</span>
          <div className="ai-bot-pill">
            <span className="ai-dot" />
            AI Agent is active
          </div>
        </div>
        <div className="typing-bubble">
          <div className="typing-dots">
            <span /><span /><span />
          </div>
          <span className="typing-label">AI Agent is typing a response…</span>
        </div>
      </div>

      {/* Hero */}
      <div className="hero-eyebrow">24/7 AI-Powered Customer Success</div>
      <h1 className="hero-title">
        Your Support Agent that <em>never sleeps.</em>
      </h1>
      <p className="hero-subtitle">
        Instant help via Email, WhatsApp & Web — AI responds in under 3 seconds, any time.
      </p>

      {/* Stats */}
      <div className="stats-row">
        {[
          { val: '<3s', lbl: 'Response' },
          { val: '24/7', lbl: 'Available' },
          { val: '99.9%', lbl: 'Uptime' },
          { val: '10', lbl: 'Languages' },
          { val: '$74K', lbl: 'Saved/yr' },
        ].map((s) => (
          <div className="stat-item" key={s.lbl}>
            <div className="stat-val">{s.val}</div>
            <div className="stat-lbl">{s.lbl}</div>
          </div>
        ))}
      </div>

      {/* Channels */}
      <div className="ch-list">
        <div className="ch-item">
          <span className="ch-icon">✉️</span>
          <div className="ch-info">
            <div className="ch-name">Email Support</div>
            <div className="ch-sub">support@techcorp.io</div>
          </div>
          <span className="ch-badge badge-active">Active</span>
        </div>
        <div className="ch-item">
          <span className="ch-icon">💬</span>
          <div className="ch-info">
            <div className="ch-name">WhatsApp</div>
            <div className="ch-sub">+1 (415) 555-0100</div>
          </div>
          <span className="ch-badge badge-active">Active</span>
        </div>
        <div className="ch-item">
          <span className="ch-icon">🌐</span>
          <div className="ch-info">
            <div className="ch-name">Web Form</div>
            <div className="ch-sub">You are here</div>
          </div>
          <span className="ch-badge badge-here">Here</span>
        </div>
      </div>
    </div>
  );
}
