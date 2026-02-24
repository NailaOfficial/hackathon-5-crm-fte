'use client';
import { CAT_DETAILS } from '@/lib/data';

interface Props {
  catKey: string;
  onBack: () => void;
}

export default function CategoryDetailPage({ catKey, onBack }: Props) {
  const d = CAT_DETAILS[catKey];
  if (!d) return null;
  const { hero, features, process, stats, cta } = d;

  return (
    <div className="cat-detail-page">
      {/* Hero */}
      <div className="cat-hero" style={{ background: `linear-gradient(135deg, rgba(10,10,15,0.98) 0%, rgba(15,15,23,0.95) 100%)` }}>
        <div
          className="cat-hero-glow"
          style={{ background: hero.color }}
        />
        <div className="cat-hero-content">
          <button className="cat-hero-back" onClick={onBack}>← Back to Form</button>
          <div className="cat-hero-icon">{hero.icon}</div>
          <div className="cat-hero-tag">{hero.tag}</div>
          <h1 className="cat-hero-title">
            {hero.title.split('\n').map((line, i) => (
              <span key={i}>{line}{i === 0 && <br />}</span>
            ))}
          </h1>
          <p className="cat-hero-desc">{hero.desc}</p>
          <span className="cat-hero-badge">
            <span className="ai-dot" />
            {hero.badge}
          </span>
        </div>
      </div>

      {/* Features */}
      <div className="cat-content-section">
        <h2 className="cat-content-title">What We Handle</h2>
        <div className="cat-features">
          {features.map((f, i) => (
            <div className="cat-feature" key={i}>
              <div className="cat-feature-icon">{f.icon}</div>
              <div className="cat-feature-title">{f.title}</div>
              <div className="cat-feature-desc">{f.desc}</div>
            </div>
          ))}
        </div>

        {/* Process */}
        <h2 className="cat-content-title">Resolution Process</h2>
        <div className="cat-process">
          {process.map((p, i) => (
            <div className="cat-process-step" key={i}>
              <div className="cat-step-num">{i + 1}</div>
              <div>
                <div className="cat-step-title">{p.title}</div>
                <div className="cat-step-desc">{p.desc}</div>
              </div>
            </div>
          ))}
        </div>

        {/* Stats */}
        <h2 className="cat-content-title">Performance Metrics</h2>
        <div className="cat-stats-bar">
          {stats.map((s, i) => (
            <div className="cat-stat-pill" key={i}>
              <div className="cat-stat-val">{s.val}</div>
              <div className="cat-stat-lbl">{s.lbl}</div>
            </div>
          ))}
        </div>

        {/* CTA */}
        <div className="cat-cta-box">
          <div>
            <div className="cat-cta-title">{cta.title}</div>
            <div className="cat-cta-desc">{cta.desc}</div>
          </div>
          <button className="cat-cta-btn" onClick={onBack}>
            {cta.btn} →
          </button>
        </div>
      </div>
    </div>
  );
}
