# Agentic AI Studio

**Live Deployment:** https://agentic-ai-studio-vert.vercel.app

Educational capability showcase for **Agentic AI (multi-agent & system-level paradigms)** — progressing from beginner mental models to intermediate topologies and professional governance patterns.

Runs 100% locally with deterministic simulated execution: **no external LLM API keys, no external network calls, and no external CDN assets**.

## Companion Repository

- **AI Agents Studio (Single-Agent Paradigm):** https://github.com/vaibhav2616/ai-agents-studio

## Routes

- `/` — Overview & 3-tier learning path
- `/foundations` — **Beginner**: System agency definitions, analogies, and AI Agents vs. Agentic AI distinction
- `/architecture` — **Intermediate**: Multi-agent topologies, shared blackboards, and inline SVG diagram
- `/workflows` — **Interactive Lab**: `supervisor_delegation`, `debate_consensus`, and `hitl_resilience`
- `/patterns` — **Professional**: A2A interoperability, HITL approval gates, circuit breakers, and metrics
- `/compare` — **Comparison**: 8-dimension matrix & interactive paradigm recommender (`POST /api/compare`)
- `/health` — JSON health check (`mode: "simulated-local"`)

## Run Locally

```bash
python -m pip install -r requirements.txt
python -m agentic_ai_app
```

Open `http://127.0.0.1:8002` in your browser.

See [`RESEARCH.md`](RESEARCH.md) for the companion Beginner-to-Professional research synthesis.
