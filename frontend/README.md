# 🌐 Customer Success FTE — Frontend

> Next.js 14 frontend for TechCorp AI-powered support system.  
> Built by **Naila Ameer** | GIAIC Hackathon 5

---

## 📁 Structure
```
frontend/
├── src/
│   ├── app/
│   │   ├── page.tsx                  ← Main entry point
│   │   ├── layout.tsx                ← Root layout
│   │   └── api/
│   │       └── submit-ticket/
│   │           └── route.ts          ← Ticket submission API
│   ├── components/
│   │   ├── SupportForm.tsx           ← Main support form (REQUIRED)
│   │   ├── ChatPanel.tsx             ← AI chat interface
│   │   ├── LandingPage.tsx           ← Landing page
│   │   ├── LeftPanel.tsx             ← Navigation panel
│   │   ├── CategoryDetailPage.tsx    ← Category detail view
│   │   ├── LiveClock.tsx             ← 24hr live clock
│   │   ├── TickerBar.tsx             ← Status ticker bar
│   │   └── Tooltip.tsx               ← Tooltip component
│   ├── lib/
│   │   ├── data.ts                   ← Static data
│   │   └── audio.ts                  ← Sound effects
│   └── styles/
│       └── globals.css               ← Dark theme (TechCorp Gold)
├── public/
│   └── robot.png                     ← AI mascot
├── Dockerfile
├── next.config.js
├── tsconfig.json
└── package.json
```

---

## 🚀 Quick Start
```bash
# Install dependencies
npm install

# Development
npm run dev
# Open http://localhost:3000

# Production build
npm run build
npm start

# Docker
docker build -t fte-frontend .
docker run -p 3000:3000 fte-frontend
```

---

## ✨ Key Components

### SupportForm.tsx (Required Deliverable)
Multi-channel web support form with:
- Name, Email, Subject validation
- 5 categories: General, Technical, Billing, Bug Report, Feedback
- 3 priority levels: Low, Medium, High
- 10 language support with RTL
- Real-time character counter
- Success screen with Ticket ID
- Loading states and error handling

### ChatPanel.tsx
- AI-powered chat interface
- Real-time responses
- Message history
- Channel: web_form

### LandingPage.tsx
- TechCorp dark theme UI
- Gold accent colors
- Animated elements
- 24/7 availability display

---

## 🌍 Supported Languages

| Language | Code | RTL |
|----------|------|-----|
| English | en | No |
| اردو | ur | Yes |
| العربية | ar | Yes |
| 中文 | zh | No |
| Español | es | No |
| Français | fr | No |
| Deutsch | de | No |
| हिंदी | hi | No |
| 日本語 | ja | No |
| Português | pt | No |

---

## 📡 API Integration
```typescript
// Submit support ticket
POST /api/submit-ticket
{
  name: string,
  email: string,
  subject: string,
  category: 'general' | 'technical' | 'billing' | 'bug_report' | 'feedback',
  priority: 'low' | 'medium' | 'high',
  message: string
}

// Response
{
  ticket_id: string,
  message: string,
  estimated_response_time: string
}
```

---

## 🎨 Design System

| Element | Value |
|---------|-------|
| Theme | Dark |
| Primary Color | TechCorp Gold `#F5A623` |
| Background | `#0A0A0A` |
| Font | Inter |
| Border Radius | 8px |

---

## 🐳 Docker
```bash
docker build -t fte-frontend .
docker run -p 3000:3000 \
  -e NEXT_PUBLIC_API_URL=http://localhost:8000 \
  fte-frontend
```

---

## ⚙️ Environment Variables
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=TechCorp Support
```

---

*Part of CRM Digital FTE Factory | GIAIC Hackathon 5*  
*Built by Naila Ameer 🇵🇰*