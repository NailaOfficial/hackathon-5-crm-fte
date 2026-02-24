'use client';
import { useState, useRef, useEffect } from 'react';
import { chime } from '@/lib/audio';

interface Msg { role: 'bot' | 'user'; text: string; }

function getSmartReply(msg: string): string {
  const m = msg.toLowerCase().trim();

  // ── Greetings ──
  if (/^(hi|hello|hey|salam|assalam|السلام|hola|bonjour|namaste|oi|howdy)[\s!?.,]*$/.test(m) || /^(good (morning|evening|afternoon)|asslamu alaikum)/.test(m))
    return "Hello! 👋 Welcome to **TechCorp AI Support**!\n\nI'm your 24/7 AI assistant. I can help you with:\n\n🔧 **Technical** — Bugs, errors, API issues\n💳 **Billing** — Invoices, refunds, charges\n👤 **Account** — Login, 2FA, security\n📦 **Shipping** — Tracking, delivery issues\n↩️ **Returns** — Refunds, exchanges\n\nWhat can I help you with today?";

  if (/how are you|kaisa ho|aap kaise/.test(m))
    return "Running at 99.97% uptime — all systems go! 😄\n\nMore importantly, how can I help **you** today?";

  if (/what('s| is) your name|aapka naam|kaun ho/.test(m))
    return "I'm **TechCorp AI Agent** — your 24/7 customer support assistant! 🤖\n\nI was built for the GIAAC Hackathon 5 to demonstrate AI-powered customer success.\n\n**I can help with:** orders, billing, technical issues, returns, and much more!";

  // ── About the Project ──
  if (/project|hackathon|giaac|kis liye|purpose|kyu banaya|why (was|is)|what is this/.test(m))
    return "🏆 **GIAAC Hackathon 5 — Digital FTE Project!**\n\nThis is **TechCorp AI Customer Success Agent** — a fully automated customer support system.\n\n**What it does:**\n• 🤖 AI handles support tickets automatically\n• 📧 Email support via Gmail\n• 💬 WhatsApp support via Twilio\n• 🌐 Web form with 10 languages\n• 📊 Real-time dashboard & analytics\n\n**Tech Stack:**\n• Next.js 14 + TypeScript (Frontend)\n• FastAPI Python (Backend)\n• OpenAI GPT-4o (AI Engine)\n• Twilio (WhatsApp)\n• PostgreSQL + Kafka\n\nGoal: Replace a human support team with AI that works 24/7! 💪";

  if (/kisne banaya|who (made|built|created)|developer|team/.test(m))
    return "🏭 Built for **GIAAC Hackathon 5** — a project competition!\n\n**Purpose:** Demonstrate how AI can fully replace a customer support team (Digital FTE = Full-Time Employee)\n\n**Features completed:**\n✅ 10-language support form\n✅ AI chat assistant (that's me! 👋)\n✅ WhatsApp integration (Twilio)\n✅ Email integration (Gmail)\n✅ Real-time ticker dashboard\n✅ Live clock & status monitoring\n\nPretty impressive for a hackathon project, right? 😄";

  if (/fte|full.?time|employee|digital fte/.test(m))
    return "💡 **Digital FTE = Digital Full-Time Employee!**\n\nThe concept: Instead of hiring human customer support agents, use AI that:\n• Works 24/7 (no breaks, no sick days!)\n• Responds in < 3 seconds\n• Handles 1000s of tickets simultaneously\n• Costs 96% less than human team\n• Saves companies ~$74K/year\n\nThis project demonstrates exactly that concept! 🚀";

  // ── Track & Shipping ──
  if (/track|tracking|where is my (order|package)|shipment/.test(m))
    return "📦 I can help track your order!\n\nPlease share your **order number** (format: TC-XXXXX) and I'll check the live status.\n\nFind it in:\n• Your confirmation email\n• Account dashboard → 'Orders'";

  if (/not (delivered|arrived|received)|package.*missing|missing.*package/.test(m))
    return "😟 Sorry your order hasn't arrived!\n\n**Please share:**\n1. Order number (TC-XXXXX)\n2. Expected delivery date\n3. Your city\n\nI'll contact the carrier and get an update within 30 minutes.";

  // ── Billing ──
  if (/charged.*twice|double.*charged|duplicate.*charge/.test(m))
    return "⚠️ Duplicate charge — I'll prioritize this!\n\n**To process your refund:**\n1. Transaction date\n2. Last 4 digits of card\n3. Amount charged\n\nRefunds appear in **3-5 business days**.";

  if (/refund|money back|wapas/.test(m))
    return "↩️ Refund request!\n\n**Policy:**\n• Full refund within 30 days\n• Prorated after 30 days\n• Defective items: full refund anytime\n\nShare your order/invoice number and reason.";

  if (/invoice|receipt|billing/.test(m))
    return "🧾 Find invoices at:\n📍 **Settings → Billing → Invoice History**\n\nNeed a specific one? Share month/year and I'll email a copy.";

  if (/price|how much|pricing|plan|cost/.test(m))
    return "💰 **TechCorp Plans:**\n\n• **Starter** — $29/mo (Small teams)\n• **Pro** — $79/mo (Growing businesses)\n• **Enterprise** — $199/mo (Large orgs)\n\nAll include 24/7 AI support, 10 languages, all channels.\n\nWant more details?";

  // ── Technical ──
  if (/not working|broken|error|bug|crash|issue|problem|help/.test(m))
    return "🔧 Let's troubleshoot!\n\n**Please share:**\n1. What happens? (error message?)\n2. When did it start?\n3. Browser/device?\n4. Steps to reproduce\n\nCritical issues get a **5-minute** response.";

  if (/api|webhook|integration|sdk|endpoint/.test(m))
    return "⚙️ **API Support:**\n\n• Base URL: `api.techcorp.io/v2`\n• Rate limits: 1000/min (Starter), 5000/min (Pro)\n• Status: `status.techcorp.io`\n\nCheck API key in Settings → Developer.\n\nWhat error are you getting?";

  if (/slow|performance|loading|timeout/.test(m))
    return "🐌 Performance issues!\n\n**Quick fixes:**\n1. Clear browser cache (Ctrl+Shift+Delete)\n2. Try incognito mode\n3. Check status.techcorp.io\n\nStill slow? Share your account region and when it started.";

  // ── Account ──
  if (/password|forgot|reset|cant login|cannot login|login.*fail/.test(m))
    return "🔑 **Password Reset:**\n\n1. Login page → **'Forgot Password'**\n2. Enter your email\n3. Check inbox for link (2-3 mins)\n\nNot receiving? Check spam or share your email — I'll resend manually.";

  if (/2fa|two.?factor|authenticator|mfa/.test(m))
    return "🔐 **2FA Issues:**\n\n**Have backup codes?** Use one to login, then re-setup in Security settings.\n\n**Lost access?** Our security team verifies via email + payment — ~15-20 minutes.\n\nType **'human agent'** for immediate help.";

  if (/gdpr|delete.*account|data deletion|privacy/.test(m))
    return "🗑️ **Data Deletion (GDPR Art. 17):**\n\n• Deleted from all systems\n• Removed from backups within 30 days\n• Confirmation email sent\n\n⚠️ This is irreversible. 7-day grace period applies.\n\nShall I proceed?";

  // ── Returns ──
  if (/return|exchange|wrong.*item|defect|damaged/.test(m))
    return "↩️ **Return Process:**\n\n1. Submit return form (2 mins)\n2. Label emailed within 1 hour\n3. Drop off at any carrier\n4. Refund in 5 business days\n\nDefective items = priority + free return shipping!\n\nWhat's wrong with your item?";

  // ── Human agent ──
  if (/human|agent|real person|speak.*to|escalate/.test(m))
    return "👨‍💻 **Connecting to human agent!**\n\nEstimated wait: **< 15 minutes**\n\nA specialist will review this conversation — no need to repeat yourself!\n\n**Contact directly:**\n📧 support@techcorp.io\n💬 WhatsApp: +1 (415) 555-0100";

  // ── Contact ──
  if (/email|whatsapp|phone|contact|reach/.test(m))
    return "📬 **Contact TechCorp:**\n\n• 📧 support@techcorp.io\n• 💬 WhatsApp: +1 (415) 555-0100\n• 🌐 Web Form: You're here! (fastest)\n\n**Response times:**\n• AI: Instant (< 3s)\n• Critical: < 5 minutes\n• Standard: < 1 hour";

  if (/hours|open|available|24/.test(m))
    return "🕐 **24/7/365 — We never close!**\n\n• 🤖 AI Agent: Always instant\n• 👥 Human Agents: 24/7 all time zones\n• 🔴 Critical: < 5 min response\n• 🟡 Standard: < 1 hour";

  // ── Languages ──
  if (/language|hindi|urdu|arabic|chinese|spanish|french|german|japanese/.test(m))
    return "🌍 **10 Languages Supported:**\n\n🇺🇸 English • 🇵🇰 اردو • 🇸🇦 العربية • 🇨🇳 中文\n🇪🇸 Español • 🇫🇷 Français • 🇩🇪 Deutsch\n🇮🇳 हिंदी • 🇯🇵 日本語 • 🇧🇷 Português\n\nUse the **language selector** at the top of the form including RTL support for Arabic & Urdu!";

  // ── Thanks ──
  if (/thank|thanks|shukriya|شكرا|gracias|merci|shukriya/.test(m))
    return "You're very welcome! 😊\n\nAnything else I can help with? You can also:\n• Submit a detailed ticket via the form above\n• Reach us on WhatsApp anytime\n\nHave a wonderful day! ⭐";

  // ── Short/unclear ──
  const wordCount = msg.split(' ').length;
  if (wordCount <= 2)
    return `I want to help with **"${msg}"**! Could you give a bit more detail?\n\n• What happened exactly?\n• When did this start?\n• What were you trying to do?\n\nMore details = faster resolution! 🎯`;

  return `I'm processing your message! 🤖\n\nFor the **fastest resolution**, please use the **support form** above — our AI responds in under 3 seconds.\n\nOr click one of the quick buttons below to get instant help:\n👇 **Track order • Billing • Technical • Return**`;
}

export default function ChatPanel() {
  const [open, setOpen] = useState(false);
  const [msgs, setMsgs] = useState<Msg[]>([
    { role: 'bot', text: "👋 **Welcome to TechCorp AI Support!**\n\nI'm your 24/7 AI assistant — built for the GIAAC Hackathon 5 project.\n\nI can help with orders, billing, technical issues, returns, and more!\n\n**How can I assist you today?**" }
  ]);
  const [input, setInput] = useState('');
  const [typing, setTyping] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: 'smooth' }); }, [msgs, typing]);

  const send = (txt?: string) => {
    const text = (txt || input).trim();
    if (!text || typing) return;
    chime();
    setMsgs(prev => [...prev, { role: 'user', text }]);
    setInput('');
    setTyping(true);
    const reply = getSmartReply(text);
    setTimeout(() => {
      setTyping(false);
      setMsgs(prev => [...prev, { role: 'bot', text: reply }]);
    }, Math.min(600 + reply.length * 5, 2000));
  };

  const formatMsg = (text: string) =>
    text.split('\n').map((line, i) => {
      const html = line
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/`(.*?)`/g, '<code style="background:rgba(201,168,76,0.2);padding:1px 5px;border-radius:3px;font-size:11px;font-family:monospace">$1</code>');
      return <p key={i} style={{ margin: '1px 0', lineHeight: 1.5 }} dangerouslySetInnerHTML={{ __html: html || '&nbsp;' }} />;
    });

  return (
    <div className="chat-panel-wrap">
      {open && (
        <div className="chat-window">
          <div className="chat-header">
            <div className="chat-header-info">
              <img src="/robot.png" alt="AI" style={{ width: 32, height: 32, borderRadius: '50%', objectFit: 'cover', border: '1.5px solid var(--gold)' }}
                onError={(e) => { (e.target as HTMLImageElement).style.display='none'; }} />
              <div style={{ marginLeft: 8 }}>
                <div className="chat-name">TechCorp AI Agent</div>
                <div className="chat-status"><span className="ai-dot" style={{ width: 6, height: 6 }} />Online — replies in &lt;3s</div>
              </div>
            </div>
            <button className="chat-close" onClick={() => setOpen(false)}>✕</button>
          </div>

          <div className="chat-messages">
            {msgs.map((m, i) => (
              <div key={i} className={`chat-msg ${m.role}`}>
                <div className="chat-msg-avatar">
                  {m.role === 'bot'
                    ? <img src="/robot.png" alt="AI" style={{ width: 24, height: 24, borderRadius: '50%', objectFit: 'cover' }} onError={(e) => { (e.target as HTMLImageElement).replaceWith(Object.assign(document.createElement('span'), {textContent:'🤖'})); }} />
                    : '👤'}
                </div>
                <div className="chat-msg-bubble">{m.role === 'bot' ? formatMsg(m.text) : m.text}</div>
              </div>
            ))}
            {typing && (
              <div className="chat-msg bot">
                <div className="chat-msg-avatar">🤖</div>
                <div className="chat-msg-bubble"><div className="typing-indicator"><span /><span /><span /></div></div>
              </div>
            )}
            <div ref={bottomRef} />
          </div>

          {/* Quick replies */}
          <div style={{ padding: '6px 10px', display: 'flex', gap: 5, flexWrap: 'wrap' as const, borderTop: '1px solid rgba(201,168,76,0.1)' }}>
            {['Track order', 'Billing', 'Technical', 'Return item', 'About project', 'Contact'].map(q => (
              <button key={q} onClick={() => send(q)}
                style={{ fontSize: 10, padding: '3px 9px', borderRadius: 20, border: '1px solid var(--gold)', background: 'transparent', color: 'var(--gold)', cursor: 'pointer' }}>
                {q}
              </button>
            ))}
          </div>

          <div className="chat-input-row">
            <input className="chat-input" placeholder="Type your message..." value={input}
              onChange={e => setInput(e.target.value)}
              onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); send(); } }}
              disabled={typing} />
            <button className="chat-send" onClick={() => send()} disabled={typing}>➤</button>
          </div>
        </div>
      )}
      <button className="chat-toggle" onClick={() => { setOpen(o => !o); chime(); }}>
        {open ? '✕' : '💬'}<span className="chat-badge" />
      </button>
    </div>
  );
}
