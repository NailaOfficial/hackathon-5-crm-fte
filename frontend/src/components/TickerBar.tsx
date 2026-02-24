'use client';
import LiveClock from './LiveClock';
import { TICKERS } from '@/lib/data';

export default function TickerBar() {
  const doubled = [...TICKERS, ...TICKERS];
  return (
    <div className="ticker-bar">
      <LiveClock />
      <div className="ticker-scroll">
        <div className="ticker-track">
          {doubled.map((item, i) => (
            <div className="t-item" key={i}>
              <span>{item.i}</span>
              <span>{item.t}</span>
              <span className="t-gold">{item.g}</span>
              <span className="t-sep">◆</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
