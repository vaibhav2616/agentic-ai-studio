# Research Guide: AI Agents vs. Agentic AI (Beginner to Professional)

This document synthesizes the core concepts, architectural distinctions, and production engineering patterns implemented across both companion FastAPI applications in this workspace:

- **AI Agents Studio (`ai_agents_app/`, Port `8001`)** — micro-level single-agent autonomy
- **Agentic AI Studio (`agentic_ai_app/`, Port `8002`)** — macro-level multi-agent systems and governance

---

## 1. Executive Summary & Core Distinction

Although the terms are frequently used interchangeably, modern AI engineering draws a practical boundary between an **AI Agent** and **Agentic AI**:

| Dimension | AI Agents (`ai_agents_app`) | Agentic AI (`agentic_ai_app`) |
| :--- | :--- | :--- |
| **Unit of Focus** | One autonomous model + system prompt + local memory + callable tools | Orchestrated system of specialized agents, shared state, workflows, and governance |
| **Control Flow** | Iterative single loop (ReAct, Plan-and-Execute, Reflection) bounded by `max_steps` | Multi-hop graph/router topology: Supervisor, Hierarchical, Peer Debate, Dynamic Handoffs |
| **Memory & State** | Local scratchpad, episodic summaries, and semantic retrieval (RAG) | Shared blackboards, scoped per-agent context windows, and durable checkpoints |
| **Protocols** | Vertical agent-to-tool contracts (JSON Schema function calling, MCP) | Horizontal agent-to-agent interoperability (A2A Agent Cards, task lifecycle, artifacts) |
| **Failure Modes** | Tool schema errors, retry loops, context bloat, unsafe tool calls | Cascading cross-hop hallucinations, chatter loops, indirect prompt injection, latency |
| **Ideal Use Cases** | Support lookups, calculations, focused drafting, bounded automation | Cross-functional launches, compliance reviews, multi-perspective synthesis, gated ops |

> **Rule of Thumb:** Start with a **single AI Agent** whenever one well-scoped context window and a clean set of tools can solve the problem reliably. Move to **Agentic AI** when ambiguity, specialized roles, cross-team verification, or Human-in-the-Loop (HITL) sign-off justify multi-agent orchestration.

---

## 2. Tier 1 — Beginner Foundations

### What Is an AI Agent?
An **AI Agent** is a single autonomous computational unit that runs a **Perception → Reasoning → Action** loop:

1. **Perception:** Reads the user goal, system instructions, and structured observations from tools.
2. **Reasoning & Planning:** Uses a reasoning model to decide the next action—think internally, call a tool, revise a draft, or terminate.
3. **Memory:** Tracks short-term trajectory state (working scratchpad) alongside historical or retrieved knowledge.
4. **Tools & Actions:** Invokes typed functions (calculators, lookups, policy checks, sandboxed scripts) bounded by a hard `max_steps` budget.

- **Analogy:** A skilled solo technician at a well-stocked workbench reading a ticket, checking a manual, running calibrated tools, and verifying the fix.
- **Explore in App 1:** `GET /foundations` on `ai_agents_app` (`http://127.0.0.1:8001/foundations`).

### What Is Agentic AI?
**Agentic AI** is the system-level architecture *above* individual agents. Rather than scaling one prompt indefinitely, Agentic AI coordinates multiple specialized agents over shared state and explicit governance gates:

1. **Goal Formulation & Decomposition:** An orchestrator breaks ambiguous, long-horizon goals into bounded sub-goals with explicit retry budgets.
2. **Role Specialization & Scoped Context:** Research, analysis, and compliance live in distinct agents with narrow permissions, preventing context bloat.
3. **Shared State & Coordination:** Specialists exchange structured handoffs and artifacts via a shared blackboard instead of leaking raw conversation histories.
4. **Governance & Adaptability:** Workflows re-route around specialist timeouts, break runaway loops with circuit breakers, and pause at HITL gates (`input_required`).

- **Analogy:** A hospital surgical unit or engineering operations center with a triage router, domain specialists, peer review on a shared whiteboard, and human sign-off checklists.
- **Explore in App 2:** `GET /foundations` on `agentic_ai_app` (`http://127.0.0.1:8002/foundations`).

---

## 3. Tier 2 — Intermediate Architectures & Control Flows

### Single-Agent Control Loops (`ai_agents_app/architecture` & `/workflows`)
1. **ReAct (Reason + Act):** Interleaves `Thought -> Action -> Observation` turn-by-turn. Highly adaptive when tool responses are unpredictable; simulated in `react_loop` with `high`, `flaky`, and `failing` tool reliability modes plus `strict_json_schema` validation.
2. **Plan-and-Execute:** Generates an upfront numbered plan before sequential step execution, triggering explicit re-planning only when environment drift is detected (`plan_execute` with `simulate_drift`).
3. **Reflection (Evaluator-Optimizer):** Separates generation from structured self-critique across bounded `max_revisions` iterations (`reflection_sandbox`).

### Multi-Agent Topologies (`agentic_ai_app/architecture` & `/workflows`)
1. **Supervisor / Orchestrator-Workers:** A central `SupervisorAgent` dispatches scoped subtasks to `ResearchAgent`, `AnalystAgent`, and `ComplianceAgent`, handling `analyst_timeout` fallbacks or `compliance_reject` remediation loops (`supervisor_delegation`).
2. **Hierarchical Teams:** Two-tier delegation (`SupervisorAgent -> OpsLeadAgent -> Specialist Workers`) isolates departmental context and mirrors approval chains.
3. **Peer-to-Peer Debate & Shared Blackboard:** `Proposer`, `Skeptic`, and `Synthesizer` agents iterate across direct messages (`peer_debate`) or shared state reads/writes (`blackboard`) until reaching `consensus_threshold` (`debate_consensus`).
4. **Dynamic Handoffs:** Typed JSON handoff envelopes pass minimal verified artifacts and directives instead of raw unbounded chat logs.

---

## 4. Tier 3 — Professional Production Patterns

### Single-Agent Reliability & Safety (`ai_agents_app/patterns`)
- **Model Context Protocol (MCP):** Separates vertical integrations into **Tools** (actions), **Resources** (read-only context), and **Prompts** (reusable templates), treating external tool outputs as untrusted data.
- **Sandboxed Execution & Least Privilege:** Run parsers or code helpers in ephemeral isolated environments with scoped read/write permissions and PII inspection.
- **Idempotency Keys & Budgets:** Attach deterministic idempotency keys to mutating tool calls so retries never duplicate writes, alongside hard `max_steps` and token caps.
- **Evaluation Metrics:** Task Success Rate, Tool Argument Accuracy, Trajectory Efficiency, and Self-Correction Recovery Rate.

### Multi-Agent Interoperability, HITL & Resilience (`agentic_ai_app/patterns`)
- **Agent-to-Agent (A2A) Concepts:** Capability discovery via Agent Cards, explicit task lifecycles (`submitted -> working -> input_required -> completed / failed`), typed artifact exchange, and cross-boundary trust validation.
- **Human-in-the-Loop (HITL) Gates:** Risk-tiered checkpoints (`auto_approve`, `human_approve`, `human_reject`, `pause_pending`) simulated in `hitl_resilience`.
- **Resilience Defenses:**
  - **Circuit Breakers:** Halt `cascading_loop` hop cycles before budgets implode.
  - **Hop Sanitization Guardrails:** Strip indirect `prompt_injection` directives crossing agent trust boundaries.
- **Evaluation Metrics:** End-to-End Goal Completion Rate, Handoff & Routing Precision, Consensus Convergence Rate, Guardrail/HITL Intervention Precision, and System Cost/Latency per Outcome.

---

## 5. Interactive Paradigm Recommender Formula

Both apps implement an identical deterministic workload analyzer (`POST /api/compare`) on `/compare` so learners can test how 5 workload dimensions shift the recommendation between `ai_agent`, `hybrid`, and `agentic_ai`:

- `task_ambiguity` (`1`–`5`)
- `subtask_count` (`1`–`10`)
- `requires_specialization` (`bool`)
- `requires_human_approval` (`bool`)
- `tolerance_for_latency` (`"low"` | `"medium"` | `"high"`)

Low ambiguity, low latency tolerance, and fewer subtasks without specialization favor a focused **AI Agent**; high ambiguity, many coupled subtasks, distinct domain specialization, and HITL governance push the fit score toward **Agentic AI**.
