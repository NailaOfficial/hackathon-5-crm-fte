# ⚙️ Customer Success FTE — Backend

> FastAPI + OpenAI Agents SDK backend for 24/7 AI customer support.  
> Built by **Naila Ameer** | GIAIC Hackathon 5

---

## 📁 Structure
```
backend/
├── agent/
│   ├── customer_success_agent.py  ← OpenAI Agents SDK definition
│   ├── tools.py                   ← @function_tool definitions (5 tools)
│   ├── prompts.py                 ← System prompts (channel-aware)
│   └── formatters.py             ← Channel-specific formatting
├── channels/
│   ├── gmail_handler.py           ← Gmail API + Pub/Sub
│   ├── whatsapp_handler.py        ← Twilio WhatsApp
│   └── web_form_handler.py        ← Web form endpoint
├── workers/
│   ├── message_processor.py      ← Kafka consumer + agent runner
│   └── metrics_collector.py      ← Background metrics collector
├── database/
│   ├── schema.sql                 ← PostgreSQL schema (CRM)
│   ├── queries.py                 ← Async database queries
│   ├── seed.sql                   ← Sample data
│   └── migrations/
│       ├── 001_initial_schema.sql
│       └── 002_seed_data.sql
├── api/
│   └── main.py                   ← FastAPI application
├── Dockerfile
└── requirements.txt
```

---

## 🚀 Quick Start
```bash
# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Fill in API keys

# Run database migrations
psql -U postgres -d fte_db -f database/schema.sql
psql -U postgres -d fte_db -f database/seed.sql

# Start API server
uvicorn api.main:app --reload --port 8000

# Swagger UI
open http://localhost:8000/docs

# Start Kafka worker (separate terminal)
python workers/message_processor.py
```

---

## 🧠 Agent Architecture

### OpenAI Agents SDK Implementation
```python
customer_success_agent = Agent(
    name="Customer Success FTE",
    model="gpt-4o",
    instructions=CUSTOMER_SUCCESS_SYSTEM_PROMPT,
    tools=[
        search_knowledge_base,   # Search product docs
        create_ticket,           # Log interactions
        get_customer_history,    # Cross-channel history
        escalate_to_human,       # Hand off to human
        send_response            # Channel-aware reply
    ]
)
```

### Required Tool Execution Order
```
1. create_ticket          → Log every interaction
2. get_customer_history   → Check cross-channel context  
3. search_knowledge_base  → Find relevant docs
4. escalate_to_human      → If needed
5. send_response          → Always last
```

---

## 📡 API Endpoints

### Web Form
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/support/submit` | Submit support form |
| GET | `/support/ticket/{id}` | Get ticket status |

### Webhooks
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/webhooks/gmail` | Gmail Pub/Sub notifications |
| POST | `/webhooks/whatsapp` | Twilio WhatsApp messages |
| POST | `/webhooks/whatsapp/status` | Message delivery status |

### Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/metrics/channels` | Per-channel metrics |
| GET | `/customers/lookup` | Find customer by email/phone |
| GET | `/conversations/{id}` | Full conversation history |
| GET | `/health` | System health check |

---

## 🗄️ Database Schema (PostgreSQL CRM)
```sql
customers              ← Unified profiles (email + phone)
customer_identifiers   ← Cross-channel identity (email/whatsapp)
conversations          ← Conversation threads per channel
messages               ← All messages with channel metadata
tickets                ← Support ticket lifecycle
knowledge_base         ← Product docs + vector embeddings
channel_configs        ← Per-channel configuration
agent_metrics          ← Performance metrics
```

### Setup Database
```bash
# Create database
createdb fte_db

# Run schema
psql -d fte_db -f database/schema.sql

# Run migrations
psql -d fte_db -f database/migrations/001_initial_schema.sql
psql -d fte_db -f database/migrations/002_seed_data.sql
```

---

## 📨 Kafka Topics

| Topic | Purpose |
|-------|---------|
| `fte.tickets.incoming` | All incoming tickets (unified) |
| `fte.channels.email.inbound` | Gmail inbound |
| `fte.channels.whatsapp.inbound` | WhatsApp inbound |
| `fte.channels.webform.inbound` | Web form inbound |
| `fte.escalations` | Escalation events |
| `fte.metrics` | Performance metrics |
| `fte.dlq` | Dead letter queue |

---

## 🌐 Channel Integration

### Gmail Setup
```bash
# 1. Enable Gmail API in Google Cloud Console
# 2. Download credentials.json
# 3. Set up Pub/Sub topic for push notifications
# 4. Add to .env:
GMAIL_CREDENTIALS=path/to/credentials.json
GMAIL_PUBSUB_TOPIC=projects/your-project/topics/gmail-push
```

### WhatsApp Setup (Twilio Sandbox)
```bash
# 1. Create Twilio account
# 2. Join WhatsApp Sandbox
# 3. Set webhook URL: https://your-domain/webhooks/whatsapp
# 4. Add to .env:
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
```

---

## 🚨 Escalation Rules

| Trigger | Reason Code | Urgency |
|---------|-------------|---------|
| "lawyer/legal/sue" mentioned | `legal_threat` | Critical |
| Profanity/aggressive language | `angry_customer` | High |
| Sentiment score < 0.3 | `negative_sentiment` | High |
| Pricing/refund question | `pricing_inquiry` | Normal |
| 2 failed knowledge searches | `knowledge_gap` | Normal |
| "human/agent" on WhatsApp | `human_requested` | Normal |

---

## 🧪 Testing
```bash
# Agent tests
pytest tests/test_agent.py -v

# Channel tests  
pytest tests/test_channels.py -v

# E2E tests
pytest tests/test_multichannel_e2e.py -v

# All tests
pytest tests/ -v --tb=short

# Load test
locust -f tests/load_test.py --host=http://localhost:8000
```

---

## 🐳 Docker
```bash
docker build -t fte-backend .
docker run -p 8000:8000 \
  -e OPENAI_API_KEY=your_key \
  -e POSTGRES_HOST=host.docker.internal \
  fte-backend
```

---

## ☸️ Kubernetes
```bash
# Deploy all
kubectl apply -f k8s/all-manifests.yaml

# Check status
kubectl get pods -n customer-success-fte

# View logs
kubectl logs -f deployment/fte-api -n customer-success-fte
kubectl logs -f deployment/fte-message-processor -n customer-success-fte

# Scale workers
kubectl scale deployment/fte-message-processor \
  --replicas=5 -n customer-success-fte
```

---

## ⚙️ Environment Variables
```env
# OpenAI
OPENAI_API_KEY=your_key

# PostgreSQL
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=fte_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password

# Kafka
KAFKA_BOOTSTRAP_SERVERS=localhost:9092

# Gmail
GMAIL_CREDENTIALS=credentials.json

# Twilio
TWILIO_ACCOUNT_SID=your_sid
TWILIO_AUTH_TOKEN=your_token
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886

# App
ENVIRONMENT=production
LOG_LEVEL=INFO
```

---

## 📊 Performance Targets

| Metric | Target |
|--------|--------|
| Response Time | < 3 seconds |
| P95 Latency | < 3 seconds |
| Uptime | > 99.9% |
| Escalation Rate | < 20% |
| Accuracy | > 85% |
| Cross-channel ID | > 95% |

---

*Part of CRM Digital FTE Factory | GIAIC Hackathon 5*  
*Built by Naila Ameer 🇵🇰*
```

