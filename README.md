# Credit-Which

**AI-Powered Personalized Credit Card Recommendation & Transaction Optimization Platform**

A production-grade decision intelligence platform that analyzes a user's financial profile, spending behavior, transaction intent, eligibility constraints, and current issuer offers to recommend the optimal credit card for a specific purchase or long-term usage pattern, with transparent reasoning and reward simulation.

## Architecture

```
User → Next.js Frontend → FastAPI API Gateway → Decision Intelligence Layer
                                      ↓
    ┌─────────────┬─────────────┬─────────────┬─────────────┐
    ↓             ↓             ↓             ↓             ↓
Profile      Intent       Eligibility    Reward        Ranking
Service      Parser       Engine         Simulator     Engine
    └─────────────┴─────────────┴─────────────┴─────────────┘
                                      ↓
                           Explanation Service (LLM)
                                      ↓
                                JSON Response
```

## Core Principles

1. **LLM never determines ground truth recommendation** — deterministic engine decides
2. **All financial calculations deterministic** — exact arithmetic, no estimates
3. **All eligibility constraints hard-coded/configurable** — binary filtering, not scoring
4. **Dynamic offers separate from static product knowledge**
5. **Structured domain ontology first**
6. **Every recommendation explainable**
7. **Full observability**

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, Pydantic, Celery
- **Frontend**: Next.js 14, TypeScript, TailwindCSS, Recharts
- **Databases**: PostgreSQL, Neo4j, Qdrant, Redis
- **ML**: LightGBM, XGBoost, scikit-learn
- **LLM**: OpenAI / Anthropic abstraction with guardrails
- **Infra**: Docker, Prometheus, Grafana

## Quick Start

```bash
# 1. Clone and enter
cd credit-which

# 2. Environment
cp .env.example .env
# Edit .env with your keys

# 3. Boot infrastructure
make docker-up

# 4. Seed data
make seed

# 5. Run tests
make test

# 6. Open frontend
open http://localhost:3000
```

## API Usage

### Recommend
```bash
curl -X POST http://localhost:8000/api/v1/recommend   -H "Content-Type: application/json"   -d '{
    "transaction_text": "Booking Marriott Goa for 45000",
    "compare_top_n": 5
  }'
```

### Profile
```bash
curl -X POST http://localhost:8000/api/v1/profile   -H "Content-Type: application/json"   -d '{
    "annual_income": 1800000,
    "monthly_spend": 90000,
    "credit_score": 780,
    "reward_preference": "travel",
    "travel_frequency": "high"
  }'
```

## Project Structure

```
credit-which/
├── apps/
│   ├── api/           # FastAPI application
│   ├── frontend/      # Next.js application
│   └── worker/        # Celery workers
├── services/          # Domain services
├── ml/                # Machine learning models
├── graph/             # Neo4j knowledge graph
├── rag/               # Qdrant vector RAG
├── infra/             # Docker, Terraform, K8s
└── tests/             # Test suites
```

## Decision Engine Pipeline

1. **Intent Parsing** — Extract merchant, amount, category, geography
2. **Candidate Retrieval** — Pre-filter cards by intent + user preference
3. **Eligibility Filtering** — Hard constraints (income, credit score, city)
4. **Offer Resolution** — Active merchant/issuer/network promotions
5. **Reward Simulation** — Deterministic net value computation
6. **Optimization** — Maximize utility under constraints
7. **Ranking** — Weighted multi-signal scoring
8. **Explanation** — LLM verbalizes structured facts only

## License

MIT
