'use client';
import { chime } from '@/lib/audio';
import TickerBar from './TickerBar';

interface Props { onStart: () => void; }

export default function LandingPage({ onStart }: Props) {
  const handleStart = () => { chime(); onStart(); };

  return (
    <>
      {/* TickerBar - landing page ke bahar, bilkul top pe fixed */}
      <TickerBar />

      <div className="landing-page" style={{ top: 36 }}>
        <div className="landing-gradient" />
        <div className="landing-grid" />

        <div className="landing-content">
          {/* Brand row - sirf brand, koi clock nahi */}
          <div className="landing-brand">
            <span className="landing-brand-icon">🏭</span>
            <div className="landing-brand-name">Tech<span>Corp</span></div>
          </div>

          {/* Robot Image */}
          <div className="avatar-wrapper">
            <div className="floating-ring" style={{ width: 220, height: 220 }} />
            <div className="floating-ring" style={{ width: 260, height: 260 }} />
            <img
              src="/robot.png"
              alt="TechCorp AI Agent"
              className="avatar-img"
              draggable={false}
              style={{ width: 155, height: 155, borderRadius: '50%', objectFit: 'cover' }}
              onError={(e) => {
                const target = e.target as HTMLImageElement;
                target.style.display = 'none';
                const fallback = document.createElement('div');
                fallback.style.cssText = 'font-size:80px;width:155px;height:155px;display:flex;align-items:center;justify-content:center;';
                fallback.textContent = '🤖';
                target.parentNode?.appendChild(fallback);
              }}
            />
          </div>

          {/* Active status */}
          <div className="landing-active-row">
            <span className="landing-active-dot" />
            <span style={{ fontSize: 12, color: 'var(--success)' }}>AI Agent is active</span>
            <span style={{
              fontSize: 10, padding: '2px 10px',
              background: 'rgba(0,230,118,0.12)',
              border: '1px solid rgba(0,230,118,0.25)',
              borderRadius: 20, color: 'var(--success)', marginLeft: 4
            }}>Online Now</span>
          </div>

          <div className="landing-eyebrow">24/7 AI-Powered Customer Success</div>

          <h1 className="landing-title">
            Your Support Agent that <em>never sleeps.</em>
          </h1>

          <p className="landing-sub">
            Instant help via Email, WhatsApp & Web — AI responds in under 3 seconds, any time.
          </p>

          <button className="landing-cta" onClick={handleStart}>
            🚀 Start Support Session
          </button>

          {/* Stats */}
          <div className="landing-stats">
            {[
              { val: '<3s',   lbl: 'Response'  },
              { val: '24/7',  lbl: 'Available' },
              { val: '99.9%', lbl: 'Uptime'    },
              { val: '10',    lbl: 'Languages' },
              { val: '$74K',  lbl: 'Saved/yr'  },
            ].map(s => (
              <div className="landing-stat" key={s.lbl}>
                <div className="landing-stat-val">{s.val}</div>
                <div className="landing-stat-lbl">{s.lbl}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </>
  );
}