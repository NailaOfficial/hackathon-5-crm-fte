let audioCtx: AudioContext | null = null;

function getCtx(): AudioContext | null {
  if (typeof window === 'undefined') return null;
  try {
    if (!audioCtx) audioCtx = new (window.AudioContext || (window as any).webkitAudioContext)();
    if (audioCtx.state === 'suspended') audioCtx.resume();
    return audioCtx;
  } catch { return null; }
}

function playTone(freq: number, endFreq: number, duration: number, volume: number, type: OscillatorType = 'sine') {
  try {
    const ctx = getCtx();
    if (!ctx) return;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.type = type;
    osc.frequency.setValueAtTime(freq, ctx.currentTime);
    osc.frequency.exponentialRampToValueAtTime(endFreq, ctx.currentTime + duration * 0.7);
    gain.gain.setValueAtTime(volume, ctx.currentTime);
    gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + duration);
    osc.start(ctx.currentTime);
    osc.stop(ctx.currentTime + duration);
  } catch {}
}

export function chime() { playTone(880, 1320, 0.4, 0.35); }
export function fieldFocus() { playTone(440, 660, 0.18, 0.2); }
export function categorySelect() {
  playTone(523, 659, 0.25, 0.3);
  setTimeout(() => playTone(659, 784, 0.25, 0.25), 100);
}
export function successSound() {
  [523, 659, 784, 1047].forEach((f, i) =>
    setTimeout(() => playTone(f, f * 1.05, 0.4, 0.28), i * 120)
  );
}
export function speak(text: string, voice: string) {
  try {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) return;
    const utter = new SpeechSynthesisUtterance(text);
    utter.lang = voice; utter.volume = 0.8; utter.rate = 0.85; utter.pitch = 1.0;
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utter);
  } catch {}
}
