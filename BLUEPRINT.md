# 🏛️ LexMind AI — Agentic Indian Case Law Intelligence
### 100% Open-Source · Self-Hosted · Industry-Grade · Hackathon Blueprint

> **Problem:** Structured intelligence from raw Indian legal judgments (SC + HC)
> **Stack:** Fully free & open-source | No paid API keys required
> **Date:** March 2026

---

## 1. PROBLEM DECOMPOSITION

```
Raw Judgment (50–200 pages, dense legal prose)
        │
        ├── No machine-readable structure
        ├── Issues buried in narrative
        ├── Arguments scattered across pages
        ├── Citations in 5+ Indian citation formats
        ├── Reasoning mixed with procedural text
        └── No cross-case precedent linking
```

**What we must output for every judgment:**
| Field | Description |
|---|---|
| Issue Identification | Primary + secondary legal questions |
| Petitioner's Arguments | Key points, sections cited |
| Respondent's Arguments | Key points, sections cited |
| Sections of Law Applied | Act, section, how applied |
| Precedent Analysis | Cases cited + how applied |
| Court's Reasoning | Key findings |
| Final Judgment | Outcome + relief granted |
| Headnotes | 200-word structured summary |

---

## 2. FULL OPEN-SOURCE STACK

### 2.1 LLM (Zero Cost)

| Role | Tool | Why |
|---|---|---|
| **Primary LLM** | **Ollama + Llama 3.3 70B** | Local, free, best open model |
| Faster extraction | **Ollama + Mistral 7B** | Speed-optimized agent tasks |
| Embeddings | **nomic-embed-text** (via Ollama) | 768-dim, free, fast |
| Fallback/Cloud | **Groq API** (free tier 14k RPM) | Llama 3.3 70B on Groq for free |
| Alt Cloud | **Google AI Studio** (free tier) | Gemini 2.0 Flash free |

> **Primary strategy:** Ollama locally (hackathon demo) → Groq free API (production)

### 2.2 Databases (All Self-Hosted / Free Tier)

| Role | Tool | Notes |
|---|---|---|
| **Primary DB** | **MongoDB Community** | Free, self-hosted, flexible schema |
| **Vector DB** | **Qdrant** (open-source) | Self-hosted, best-in-class |
| **Graph DB** | **Neo4j Community** | Free edition, unlimited |
| **Cache/Queue** | **Redis** (open-source) | Self-hosted |

### 2.3 Backend

| Role | Tool |
|---|---|
| API Framework | **FastAPI** (Python) |
| Agent Orchestration | **LangGraph** (open-source) |
| LLM Framework | **LangChain** (open-source) |
| PDF Parsing | **PyMuPDF** + **pdfplumber** |
| OCR | **Tesseract** (open-source) |
| NLP | **spaCy** + **en_core_web_trf** |
| Task Queue | **Celery** + Redis |
| MCP Server | **FastMCP** (open-source) |

### 2.4 Frontend

| Role | Tool |
|---|---|
| Framework | **Next.js 15** |
| UI | **shadcn/ui** + Tailwind CSS |
| Graph Viz | **Sigma.js** / **React Force Graph** |
| Charts | **Recharts** |
| PDF Viewer | **react-pdf** |
| State | **Zustand** + **TanStack Query** |

### 2.5 DevOps

| Role | Tool |
|---|---|
| Containers | **Docker** + **Docker Compose** |
| CI/CD | **GitHub Actions** |
| Monitoring | **Grafana** + **Prometheus** |
| Logs | **Loki** + **Promtail** |

---

## 3. UPGRADED ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                      INGESTION LAYER                            │
│   PDF Upload ──► OCR (Tesseract) ──► Text Extraction           │
│   Web Scraper (eCourts) ──► Raw Text ──► Chunker               │
│                   ▼ BullMQ / Celery Job Queue                   │
└─────────────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────────────┐
│               AGENTIC AI PIPELINE (LangGraph)                   │
│                                                                 │
│   ORCHESTRATOR AGENT (Llama 3.3 70B via Ollama/Groq)          │
│          │                                                      │
│   ┌──────┴──────┬─────────────┬──────────────┐                │
│   ▼             ▼             ▼              ▼                 │
│ Issue        Arguments     Sections      Judgment              │
│ Agent        Agent         Agent         Agent                 │
│   └──────────────────┬──────────────────────┘                 │
│                       ▼                                        │
│                  Precedent Agent                               │
│                       ▼                                        │
│                  Reasoning Agent                               │
│                       ▼                                        │
│                 Validation Agent ◄── retry (max 2x)           │
└─────────────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────────────┐
│                   HYBRID STORAGE LAYER                          │
│                                                                 │
│   MongoDB          Qdrant              Neo4j                   │
│   Community        (self-hosted)       Community               │
│   ──────────       ─────────────       ─────────               │
│   Raw docs         Embeddings          Case nodes              │
│   Structured       Semantic search     Precedent edges         │
│   case data        Chunk store         Judge/Section nodes     │
│   Metadata                             Knowledge Graph         │
│   Job tracking                                                 │
│                    ◄──── Redis Cache ────►                     │
└─────────────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────────────┐
│                      MCP SERVER (FastMCP)                       │
│   search_cases | get_precedents | analyze_section              │
│   get_judge_profile | trend_query | validate_citation          │
│   (Any MCP-compatible client: Claude Desktop, Cursor, etc.)   │
└─────────────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────────────┐
│                     QUERY AGENT LAYER                           │
│   NL Query Parser ──► Hybrid Retriever (Dense + Sparse)        │
│   RRF Fusion (Reciprocal Rank Fusion) ──► Re-ranker            │
└─────────────────────────────────────────────────────────────────┘
                        │
┌─────────────────────────────────────────────────────────────────┐
│                      USER INTERFACE (Next.js)                  │
│   Search Portal | Case Viewer | Graph Explorer | Dashboard     │
└─────────────────────────────────────────────────────────────────┘
```

---

## 4. MONGODB SCHEMA (Core)

```javascript
// Collection: cases
{
  _id: ObjectId,
  case_id: "SC-2023-1234",
  source: {
    url: "https://ecourts.gov.in/...",
    file_path: "/data/raw/SC-2023-1234.pdf",
    source_type: "supreme_court" | "high_court",
    scraped_at: ISODate
  },
  metadata: {
    case_number: "Criminal Appeal No. 1234 of 2023",
    court: "Supreme Court of India",
    bench: ["Justice D.Y. Chandrachud"],
    date_of_judgment: ISODate,
    petitioner: "State of Maharashtra",
    respondent: "Ramesh Kumar"
  },
  structured: {
    issue_identification: {
      primary_issue: "...",
      secondary_issues: [],
      confidence: 0.94
    },
    petitioners_arguments:  { summary, key_points, sections_cited, confidence },
    respondents_arguments:  { summary, key_points, sections_cited, confidence },
    sections_of_law:        [{ act, section, description, how_applied }],
    precedent_analysis:     { cases_cited: [{ citation, case_name, how_applied, principle }] },
    courts_reasoning:       { summary, key_findings, confidence },
    final_judgment:         { outcome, relief_granted, directions, confidence },
    headnotes: "200-word summary...",
    keywords:  ["murder", "circumstantial evidence"],
    extraction_metadata: { model_used, timestamp, validation_score, pipeline_version }
  },
  vector_ids:  { qdrant_chunk_ids: [] },
  neo4j_node_id: "...",
  status: "processed" | "ingesting" | "failed" | "pending",
  created_at: ISODate,
  updated_at: ISODate
}
```

**MongoDB Indexes:**
```javascript
db.cases.createIndex({ case_id: 1 }, { unique: true })
db.cases.createIndex({ "metadata.court": 1, "metadata.date_of_judgment": -1 })
db.cases.createIndex({ "structured.sections_of_law.section": 1 })
db.cases.createIndex({ "structured.final_judgment.outcome": 1 })
db.cases.createIndex({ "structured.keywords": 1 })
db.cases.createIndex({ status: 1, created_at: -1 })
db.cases.createIndex({ "metadata.bench": 1 })
db.cases.createIndex(
  { "structured.headnotes": "text", "metadata.case_number": "text" }
)
```

---

## 5. AGENTIC PIPELINE — AGENT PROMPTS

### Issue Agent
```
You are a senior Indian legal analyst.
Extract: primary_issue, secondary_issues[], legal_questions[], area_of_law, confidence
Rules: Use court's exact framing if available. area_of_law ∈ [Criminal, Civil, Constitutional, Tax, ...]
```

### Sections Agent
```
Extract ALL IPC/CrPC/Constitution/Special Act citations.
For each: act, section_number, description, how_applied
Indian formats: "Section 302 IPC", "Article 21", "Section 138 NI Act"
```

### Precedent Agent
```
Extract ALL case citations. Indian formats:
- AIR YYYY SC XXXX  |  (YYYY) X SCC XXX  |  YYYY SCC OnLine XXXX
For each: raw_citation, case_name, year, court, how_applied [relied_upon/distinguished/overruled]
```

### Validation Agent Logic
```python
score = (
  completeness_score * 0.30 +   # required fields present
  avg_confidence    * 0.40 +   # agent confidence avg
  citation_grounding* 0.20 +   # citations exist in source text
  outcome_consistency*0.10     # outcome consistent with reasoning
)
PASS if score >= 0.75, else RETRY (max 2x)
```

---

## 6. MCP SERVER TOOLS

```python
# mcp_server/server.py  — using FastMCP (open-source)

@mcp.tool()
async def search_cases(query, court=None, year_from=None,
                       year_to=None, section=None, outcome=None, limit=10):
    """Semantic search over Indian legal judgments."""

@mcp.tool()
async def get_precedent_chain(case_id, depth=3):
    """Traverse Neo4j precedent graph N degrees deep."""

@mcp.tool()
async def analyze_legal_section(section, act):
    """All cases citing a section + outcome distribution + trends."""

@mcp.tool()
async def get_judge_profile(judge_name):
    """Judge case history, ruling patterns, section preferences."""

@mcp.tool()
async def trend_analysis(section=None, court=None, year_from=None, year_to=None):
    """Outcome trends over time with aggregations."""

@mcp.resource("case://{case_id}")
async def get_case_resource(case_id): ...

# Run: python server.py  (stdio for Claude Desktop / Cursor integration)
```

---

## 7. API DESIGN

```
POST   /api/v1/ingestion/upload          ← Upload PDF
POST   /api/v1/ingestion/scrape          ← Trigger URL scrape
GET    /api/v1/ingestion/jobs/{job_id}   ← Job status

GET    /api/v1/cases                     ← List + filter
GET    /api/v1/cases/{case_id}           ← Full structured case
GET    /api/v1/cases/{case_id}/precedents

POST   /api/v1/search                    ← Hybrid semantic search
POST   /api/v1/search/nl                 ← Natural language query

GET    /api/v1/analytics/trends
GET    /api/v1/analytics/sections        ← Most cited sections
GET    /api/v1/analytics/judges

GET    /api/v1/graph/precedents/{case_id}
POST   /api/v1/graph/traverse
```

---

## 8. FOLDER STRUCTURE

```
lexmind-ai/
├── backend/
│   ├── app/
│   │   ├── main.py                # FastAPI entry
│   │   ├── config.py              # Pydantic settings
│   │   ├── api/v1/               # Route handlers
│   │   ├── agents/               # LangGraph agents
│   │   │   ├── orchestrator.py   # Main LangGraph graph
│   │   │   ├── issue_agent.py
│   │   │   ├── arguments_agent.py
│   │   │   ├── sections_agent.py
│   │   │   ├── precedent_agent.py
│   │   │   ├── reasoning_agent.py
│   │   │   ├── judgment_agent.py
│   │   │   └── validation_agent.py
│   │   ├── document/             # PDF parsing, chunking, OCR
│   │   ├── storage/              # MongoDB, Qdrant, Neo4j, Redis
│   │   ├── search/               # Hybrid retriever, NL parser
│   │   ├── workers/              # Celery background tasks
│   │   └── models/               # Pydantic schemas
│   ├── tests/
│   ├── Dockerfile
│   └── requirements.txt
│
├── mcp_server/
│   ├── server.py                 # FastMCP server
│   └── tools/                   # Tool implementations
│
├── frontend/
│   ├── app/                     # Next.js App Router
│   │   ├── page.tsx             # Search home
│   │   ├── cases/[id]/          # Case viewer + graph
│   │   ├── analytics/           # Dashboard
│   │   └── graph-explorer/      # Knowledge graph
│   └── components/
│
├── infra/
│   ├── docker-compose.yml
│   └── monitoring/              # Grafana + Prometheus configs
│
├── data/sample_judgments/       # 20 SC/HC PDFs for demo
├── .env.example
└── README.md
```

---

## 9. DOCKER COMPOSE (Full Stack)

```yaml
version: "3.9"
services:

  api:
    build: ./backend
    ports: ["8000:8000"]
    env_file: .env
    depends_on: [mongodb, qdrant, neo4j, redis]

  mcp_server:
    build: ./mcp_server
    ports: ["8001:8001"]

  worker:
    build: ./backend
    command: celery -A app.workers.celery_app worker -l info -c 4
    env_file: .env
    depends_on: [redis, mongodb]

  frontend:
    build: ./frontend
    ports: ["3000:3000"]

  ollama:
    image: ollama/ollama:latest
    ports: ["11434:11434"]
    volumes: ["ollama_data:/root/.ollama"]
    # After start: docker exec ollama ollama pull llama3.3:70b

  mongodb:
    image: mongo:7.0
    ports: ["27017:27017"]
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: ${MONGO_PASSWORD}
    volumes: ["mongo_data:/data/db"]

  qdrant:
    image: qdrant/qdrant:latest
    ports: ["6333:6333"]
    volumes: ["qdrant_data:/qdrant/storage"]

  neo4j:
    image: neo4j:5.15-community
    ports: ["7474:7474", "7687:7687"]
    environment:
      NEO4J_AUTH: neo4j/${NEO4J_PASSWORD}
    volumes: ["neo4j_data:/data"]

  redis:
    image: redis/redis-stack:latest
    ports: ["6379:6379"]

  grafana:
    image: grafana/grafana:latest
    ports: ["3001:3000"]

  prometheus:
    image: prom/prometheus:latest
    ports: ["9090:9090"]

volumes:
  mongo_data:
  qdrant_data:
  neo4j_data:
  ollama_data:
```

---

## 10. ENVIRONMENT VARIABLES

```bash
# .env.example

# LLM — choose one (all free)
OLLAMA_BASE_URL=http://ollama:11434      # local
GROQ_API_KEY=gsk_...                     # groq.com free tier
GOOGLE_API_KEY=...                       # aistudio.google.com free

LLM_PROVIDER=ollama                      # ollama | groq | google
LLM_MODEL=llama3.3:70b                   # or llama-3.3-70b-versatile (groq)
EMBEDDING_MODEL=nomic-embed-text         # via ollama

# MongoDB
MONGODB_URI=mongodb://admin:${MONGO_PASSWORD}@mongodb:27017
MONGO_PASSWORD=changeme
MONGODB_DB_NAME=lexmind_db

# Qdrant
QDRANT_URL=http://qdrant:6333

# Neo4j
NEO4J_URI=bolt://neo4j:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=changeme

# Redis
REDIS_URL=redis://redis:6379

# App
SECRET_KEY=your-secret-key-here
ENVIRONMENT=development
```

---

## 11. EXECUTION ROADMAP

### ⚡ Phase 0 — Setup (0–2 hrs)
```
✅ Git repo: git init lexmind-ai
✅ docker-compose.yml with all services
✅ docker compose up -d
✅ Pull Ollama models: ollama pull llama3.3  (or use Groq)
✅ MongoDB indexes created
✅ Qdrant collection created
✅ Neo4j constraints created
```

### 🔧 Phase 1 — Core Pipeline (2–8 hrs)
```
✅ PDF ingestion: PyMuPDF + Tesseract OCR
✅ Text chunker (512 tokens, 64 overlap)
✅ LangGraph graph (orchestrator + all 7 agents)
✅ MongoDB storage (raw + structured)
✅ Qdrant embedding + storage
✅ Celery background worker
✅ REST API: /upload + /cases/{id}
```

### 🔗 Phase 2 — Graph + Search (8–16 hrs)
```
✅ Neo4j node/edge creation per case
✅ Precedent relationship extraction
✅ Hybrid search (MongoDB filter + Qdrant semantic + RRF)
✅ NL query parser
✅ Complete REST API
✅ MCP server with 5 tools
```

### 🎨 Phase 3 — Frontend (16–24 hrs)
```
✅ Next.js + shadcn/ui setup
✅ Semantic search interface
✅ Case viewer (split: structured + PDF)
✅ Precedent graph (Sigma.js)
✅ Analytics dashboard (Recharts)
✅ Upload interface
```

### 🏆 Phase 4 — Polish + Demo (24–30 hrs)
```
✅ 50+ sample SC/HC judgments pre-loaded
✅ End-to-end demo flow tested
✅ Redis caching for hot cases
✅ Grafana monitoring dashboard
✅ README + setup docs
✅ 5-minute demo script practiced
```

---

## 12. DEMO SCRIPT (5 min)

```
0:00 — Show a raw 120-page Supreme Court murder case PDF
0:30 — Upload → watch real-time pipeline: Issue → Sections → Precedents
1:30 — View structured extraction: sections, arguments, judgment
2:00 — Type: "Show acquittals in murder cases citing last seen theory"
         → Semantic results with precedent chain
2:30 — Open Graph Explorer → precedent network visualization
3:00 — Analytics: Section 302 IPC ruling trends 2015–2024 (Delhi HC)
3:30 — Demo MCP in Claude Desktop:
         "Analyze Judge Chandrachud's ruling patterns on Article 21"
4:00 — NL Query: "Which judges gave most acquittals under 420 IPC?"
4:30 — Show cost: ₹0 (fully open-source, self-hosted)
```

---

## 13. KEY DIFFERENTIATORS

| Feature | Other Teams | LexMind AI |
|---|---|---|
| LLM Cost | Paid APIs | **₹0 — Ollama/Groq free** |
| MCP Integration | None | **Full MCP server** |
| Storage Strategy | Single DB | **3-layer hybrid** |
| Precedent Graph | Missing | **Neo4j 6-degree chains** |
| Self-healing | Manual | **Validation + auto-retry** |
| Indian Citations | Generic NLP | **Custom Indian format parser** |
| Monitoring | None | **Grafana + Prometheus** |

---

## 14. QUICK START

```bash
git clone https://github.com/your-org/lexmind-ai
cd lexmind-ai
cp .env.example .env            # fill in passwords only
docker compose up -d            # starts everything
docker exec lexmind-ollama-1 ollama pull llama3.3  # pull model
# OR: set GROQ_API_KEY in .env and LLM_PROVIDER=groq (instant)

# Access:
# Frontend:  http://localhost:3000
# API Docs:  http://localhost:8000/docs
# Neo4j:     http://localhost:7474
# Qdrant:    http://localhost:6333/dashboard
# Grafana:   http://localhost:3001
```

---

*LexMind AI — 100% Open Source | Built for Hackathon, Production-Ready Architecture*
