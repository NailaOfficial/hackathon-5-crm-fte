# 🏭 CRM Digital FTE Factory — Hackathon 5
### Build Your First 24/7 AI Employee: From Incubation to Production

> **Built by:** Naila Ameer | GIAIC Student  
> **Program:** Governor's Initiative for Artificial Intelligence & Computing  
> **Hackathon:** #5 — Agent Maturity Model Implementation  
> **Duration:** 48-72 Development Hours  

---

## 🎯 Executive Summary

A production-grade **Digital FTE (Full-Time Equivalent)** — an AI employee that works 24/7 without breaks, sick days, or vacations. Built following the complete **Agent Maturity Model** from Incubation to Specialization.

| Metric | Human FTE | This Digital FTE |
|--------|-----------|-----------------|
| 💰 Annual Cost | $75,000 + benefits | <$1,000/year |
| 🕐 Availability | 8hrs/day, 5 days/week | 24/7/365 |
| 📈 Scalability | 1 person = 1 stream | Auto-scales to thousands |
| 😴 Breaks/Sick Days | Yes | Never |
| 🌍 Languages | 1-2 | 10+ |

---

## 🏗️ Agent Maturity Model — Two Stages
```
STAGE 1: INCUBATION (Hours 1-16)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Claude Code (General Agent) used to:
✓ Explore problem space
✓ Discover hidden requirements  
✓ Build working prototype
✓ Define MCP server tools
✓ Crystallize agent skills

        ↓ TRANSITION ↓

STAGE 2: SPECIALIZATION (Hours 17-40)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Custom Agent built with:
✓ OpenAI Agents SDK
✓ FastAPI + PostgreSQL
✓ Kafka Event Streaming
✓ Kubernetes Deployment
✓ Multi-Channel Integration
```

---

## 📁 Project Structure
```
hackathon-5/
│
├── 📚 context/                    ← AI Knowledge Base (Dossier)
│   ├── company-profile.md         ← TechCorp SaaS profile
│   ├── product-docs.md            ← Product documentation
│   ├── sample-tickets.json        ← 74 sample tickets (3 channels)
│   ├── escalation-rules.md        ← When to involve humans
│   └── brand-voice.md             ← Communication style guide
│
├── 📋 specs/                      ← Crystallized Requirements
│   ├── discovery-log.md           ← Incubation discoveries
│   ├── customer-success-fte-spec.md ← Full specification
│   ├── skills-manifest.md         ← Agent skills definitions
│   └── transition-checklist.md    ← Stage 1→2 transition docs
│
├── 🌐 frontend/                   ← Next.js 14 (App Router)
│   ├── src/
│   │   ├── app/                   ← Pages & API routes
│   │   ├── components/            ← React components
│   │   │   ├── SupportForm.tsx    ← Main support form (REQUIRED)
│   │   │   ├── ChatPanel.tsx      ← AI chat interface
│   │   │   ├── LandingPage.tsx    ← Landing page
│   │   │   ├── LeftPanel.tsx      ← Navigation panel
│   │   │   ├── CategoryDetailPage.tsx
│   │   │   ├── LiveClock.tsx      ← 24hr live clock
│   │   │   ├── TickerBar.tsx      ← Status ticker
│   │   │   └── Tooltip.tsx
│   │   ├── lib/                   ← Utilities
│   │   └── styles/                ← Dark theme CSS
│   ├── Dockerfile
│   └── package.json
│
├── ⚙️  backend/                   ← FastAPI Python
│   ├── agent/
│   │   ├── customer_success_agent.py  ← OpenAI Agents SDK
│   │   ├── tools.py               ← @function_tool definitions
│   │   ├── prompts.py             ← System prompts
│   │   └── formatters.py         ← Channel-specific formatting
│   ├── channels/
│   │   ├── gmail_handler.py       ← Gmail API integration
│   │   ├── whatsapp_handler.py    ← Twilio WhatsApp
│   │   └── web_form_handler.py    ← Web form handler
│   ├── workers/
│   │   ├── message_processor.py  ← Kafka consumer + agent
│   │   └── metrics_collector.py  ← Background metrics
│   ├── database/
│   │   ├── schema.sql             ← PostgreSQL schema (CRM)
│   │   ├── queries.py             ← Database access
│   │   └── migrations/           ← DB migrations
│   ├── api/main.py               ← FastAPI endpoints
│   ├── Dockerfile
│   └── requirements.txt
│
├── 🗂️  web-form/                  ← Standalone HTML form
│   └── index.html                 ← Embeddable support form
│
├── ☸️  k8s/                       ← Kubernetes Manifests
│   └── all-manifests.yaml         ← Namespace, Deploy, HPA, Ingress
│
├── 🧪 tests/                      ← Complete Test Suite
│   ├── test_agent.py              ← Agent behavior tests
│   ├── test_channels.py           ← Channel-specific tests
│   ├── test_multichannel_e2e.py   ← End-to-end tests
│   ├── load_test.py               ← Locust load tests
│   └── conftest.py                ← Test configuration
│
├── mcp_server.py                  ← MCP Server (Stage 1)
├── kafka_client.py                ← Kafka producer/consumer
├── docker-compose.yml             ← Local development
└── README.md
```

---

## 🌐 Multi-Channel Architecture
```
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│    Gmail    │  │  WhatsApp   │  │  Web Form   │
│   (Email)   │  │  (Twilio)   │  │  (Next.js)  │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       └────────────────┼────────────────┘
                        ↓
              ┌─────────────────┐
              │   Kafka Queue   │
              │  (Event Stream) │
              └────────┬────────┘
                       ↓
              ┌─────────────────┐
              │  Customer       │
              │  Success FTE    │
              │  (AI Agent)     │
              └────────┬────────┘
                       ↓
            ┌──────────┴──────────┐
            ↓          ↓          ↓
         Gmail      Twilio     Web/API
         Reply      Reply      Reply
```

### Channel Specifications

| Channel | Style | Max Length | Integration |
|---------|-------|-----------|-------------|
| 📧 Email | Formal + greeting/signature | 500 words | Gmail API + Pub/Sub |
| 💬 WhatsApp | Conversational, concise | 300 chars preferred | Twilio API |
| 🌐 Web Form | Semi-formal | 300 words | FastAPI + Next.js |

---

## 🧠 Agent Skills (5 Core Skills)

| Skill | Purpose | Mandatory |
|-------|---------|-----------|
| 🔍 Knowledge Retrieval | Search product docs | When needed |
| 💭 Sentiment Analysis | Detect customer mood | Every message |
| 🚨 Escalation Decision | Hand off to human | Every response |
| 📱 Channel Adaptation | Format per channel | Every reply |
| 👤 Customer Identification | Cross-channel matching | Every message |

---

## 🗄️ Database Schema (Custom CRM)

> **Note:** No external CRM needed. PostgreSQL IS our CRM.
```sql
customers              ← Unified customer profiles
customer_identifiers   ← Cross-channel identity matching  
conversations          ← Conversation threads
messages               ← All messages with channel metadata
tickets                ← Support ticket lifecycle
knowledge_base         ← Product docs with vector embeddings
channel_configs        ← Per-channel settings
agent_metrics          ← Performance tracking
```

---

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- Docker Desktop
- PostgreSQL 16
- API Keys: OpenAI, Gmail, Twilio

### Frontend (Next.js)
```bash
cd frontend
npm install
npm run dev
# Open http://localhost:3000
```

### Backend (FastAPI)
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Fill in your API keys in .env
uvicorn api.main:app --reload --port 8000
# Swagger UI: http://localhost:8000/docs
```

### Full Stack (Docker Compose)
```bash
docker-compose up --build
# Frontend:  http://localhost:3000
# Backend:   http://localhost:8000
# Kafka UI:  http://localhost:8080
```

### Kubernetes (Production)
```bash
kubectl apply -f k8s/all-manifests.yaml
kubectl get pods -n customer-success-fte
# ✅ LIVE - Deployed on Minikube
# Namespace: customer-success-fte
# Pods: fte-api (3 replicas) + fte-message-processor (3 replicas)
# Auto-scaling: HPA configured (max 20 API pods, max 30 workers)
# Health Check: /health endpoint — 200 OK ✅
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/support/submit` | Submit web form ticket |
| GET | `/support/ticket/{id}` | Get ticket status |
| POST | `/webhooks/gmail` | Gmail Pub/Sub webhook |
| POST | `/webhooks/whatsapp` | Twilio WhatsApp webhook |
| GET | `/metrics/channels` | Channel performance metrics |
| GET | `/customers/lookup` | Find customer across channels |
| GET | `/health` | System health check |
| GET | `/docs` | Swagger UI |

---

## ✨ Features

| Feature | Status |
|---------|--------|
| 🤖 OpenAI Agents SDK | ✅ |
| 📧 Gmail Integration | ✅ |
| 💬 WhatsApp (Twilio) | ✅ |
| 🌐 Web Support Form | ✅ |
| 🗄️ PostgreSQL CRM | ✅ |
| 📨 Kafka Event Streaming | ✅ |
| ☸️ Kubernetes Deployment | ✅ |
| 🔍 Vector Search (pgvector) | ✅ |
| 📊 Channel Metrics | ✅ |
| 🚨 Auto Escalation | ✅ |
| 🌍 10 Languages (RTL) | ✅ |
| 🌙 Dark Theme UI | ✅ |
| 🕐 Live 24hr Clock | ✅ |
| 🔊 Sound Effects | ✅ |
| 🧪 Full Test Suite | ✅ |
| 🐳 Docker Support | ✅ |

---

## 🧪 Testing
```bash
# Unit tests
pytest tests/test_agent.py -v

# Channel tests
pytest tests/test_channels.py -v

# End-to-end tests
pytest tests/test_multichannel_e2e.py -v

# Load testing (Locust)
locust -f tests/load_test.py --host=http://localhost:8000
```

### Test Coverage
| Test File | Coverage |
|-----------|---------|
| `test_agent.py` | Agent behavior, escalation, tools |
| `test_channels.py` | Gmail, WhatsApp, Web Form handlers |
| `test_multichannel_e2e.py` | Cross-channel E2E flows |
| `load_test.py` | 24/7 readiness, 100+ concurrent users |

---

## 📊 Performance Targets

| Metric | Target | 
|--------|--------|
| Response Time | < 3 seconds |
| P95 Latency | < 3 seconds |
| Uptime | > 99.9% |
| Escalation Rate | < 20% |
| Cross-channel ID | > 95% accuracy |
| Accuracy on test set | > 85% |

---

## 🌍 Supported Languages
```
English • اردو • العربية • 中文 • Español
Français • Deutsch • हिंदी • 日本語 • Português
```

---

## 🔧 Environment Variables
```env
# AI
OPENAI_API_KEY=your_key

# Database
POSTGRES_HOST=localhost
POSTGRES_DB=fte_db
POSTGRES_PASSWORD=your_password

# Gmail
GMAIL_CREDENTIALS=path/to/credentials.json

# Twilio WhatsApp
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# Kafka
KAFKA_BOOTSTRAP_SERVERS=kafka:9092
```

---

## 📚 References

- [Agent Maturity Model](https://agentfactory.panaversity.org)
- [OpenAI Agents SDK](https://platform.openai.com/docs/agents)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [Gmail API](https://developers.google.com/gmail/api)
- [Twilio WhatsApp API](https://www.twilio.com/whatsapp)

---

## 👩‍💻 Developer

**Naila Ameer**  
GIAIC Student — Quarter 4  
Governor's Initiative for Artificial Intelligence & Computing  
Pakistan 🇵🇰

> *"Building the future of AI-powered customer support — one Digital FTE at a time."*

---

<div align="center">

**🏭 CRM Digital FTE Factory | GIAIC Hackathon 5**  
Built with ❤️ by Naila Ameer | GIAIC

</div>