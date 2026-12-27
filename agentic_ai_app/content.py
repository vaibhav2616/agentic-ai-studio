"""Original educational content, inline SVG diagrams, and comparison data for Agentic AI Studio."""

from __future__ import annotations

NAV_LINKS: list[tuple[str, str]] = [
    ("/", "Overview"),
    ("/foundations", "Foundations"),
    ("/architecture", "Architecture"),
    ("/workflows", "Interactive Lab"),
    ("/patterns", "Patterns"),
    ("/compare", "Compare"),
]

DISTINCTION_CALLOUT_HTML = """
<aside class="callout-panel distinction-callout" aria-label="AI Agents vs. Agentic AI Distinction">
  <div class="callout-eyebrow">Paradigm Boundary · AI Agents vs. Agentic AI</div>
  <h3>Micro-Level Autonomy vs. Macro-Level System Agency</h3>
  <p>
    An <strong>AI Agent</strong> is a single autonomous computational unit: one reasoning model paired with a system
    prompt, local working memory, and callable tools running an iterative perception-reasoning-action loop.
    <strong>Agentic AI</strong> is the macro-level architectural paradigm above individual agents—where software
    autonomously formulates sub-goals, routes work across specialized agents, shares persistent blackboard state,
    resolves disagreements via critique or consensus, and enforces Human-in-the-Loop (HITL) governance across
    long-horizon objectives.
  </p>
  <ul class="distinction-points">
    <li><strong>AI Agent Question:</strong> "How does one model reason over tools and observations to finish a task?"</li>
    <li><strong>Agentic AI Question:</strong> "How do multiple specialists, shared state, critiques, and human gates collaborate reliably on open-ended goals?"</li>
  </ul>
</aside>
"""

ARCHITECTURE_DIAGRAM_SVG = """
<svg role="img" aria-label="Agentic AI multi-agent topology diagram showing Supervisor Router, Specialist Agents, Shared Blackboard, and HITL Governance Gate" viewBox="0 0 860 390" class="arch-svg" xmlns="http://www.w3.org/2000/svg">
  <title>Agentic AI Multi-Agent System Topology</title>
  <desc>User goal enters Supervisor Router, which dispatches scoped tasks to Research, Analyst, and Compliance specialists connected to a Shared Blackboard and protected by an HITL Gate before final delivery.</desc>
  <defs>
    <marker id="arrow-teal" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e" />
    </marker>
    <marker id="arrow-slate" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569" />
    </marker>
  </defs>

  <!-- Background Zone -->
  <rect x="14" y="14" width="832" height="362" rx="16" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5" />
  <text x="34" y="42" font-size="12" font-weight="700" fill="#0f766e" font-family="system-ui, sans-serif">MACRO SYSTEM BOUNDARY · AGENTIC AI ORCHESTRATION PLANE</text>

  <!-- Goal Input -->
  <rect x="34" y="142" width="132" height="74" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="2" />
  <text x="100" y="172" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">Long-Horizon</text>
  <text x="100" y="191" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">System Goal</text>
  <text x="100" y="207" text-anchor="middle" font-size="11" fill="#475569" font-family="system-ui, sans-serif">Budget &amp; Policy</text>

  <!-- Supervisor / Router -->
  <rect x="210" y="132" width="166" height="94" rx="12" fill="#e6fcf5" stroke="#0f766e" stroke-width="2.2" />
  <text x="293" y="164" text-anchor="middle" font-size="14" font-weight="700" fill="#0b5953" font-family="system-ui, sans-serif">Supervisor / Router</text>
  <text x="293" y="184" text-anchor="middle" font-size="11.5" fill="#0f172a" font-family="system-ui, sans-serif">Decomposes Sub-Goals</text>
  <text x="293" y="201" text-anchor="middle" font-size="11.5" fill="#0f172a" font-family="system-ui, sans-serif">Dynamic Handoffs &amp; Retry</text>
  <text x="293" y="217" text-anchor="middle" font-size="10.5" fill="#475569" font-family="monospace">A2A Task Lifecycle</text>

  <!-- Specialist Agents Column -->
  <rect x="430" y="56" width="176" height="58" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="1.8" />
  <text x="518" y="81" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">ResearchAgent</text>
  <text x="518" y="99" text-anchor="middle" font-size="11" fill="#475569" font-family="system-ui, sans-serif">Evidence &amp; Domain Context</text>

  <rect x="430" y="134" width="176" height="58" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="1.8" />
  <text x="518" y="159" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">AnalystAgent</text>
  <text x="518" y="177" text-anchor="middle" font-size="11" fill="#475569" font-family="system-ui, sans-serif">Risk, Cost &amp; Trade-Offs</text>

  <rect x="430" y="212" width="176" height="58" rx="10" fill="#ffffff" stroke="#0f766e" stroke-width="1.8" />
  <text x="518" y="237" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">ComplianceAgent</text>
  <text x="518" y="255" text-anchor="middle" font-size="11" fill="#475569" font-family="system-ui, sans-serif">Policy Critique &amp; Veto</text>

  <!-- Shared Blackboard -->
  <rect x="210" y="294" width="396" height="62" rx="10" fill="#f1f5f9" stroke="#475569" stroke-width="1.8" stroke-dasharray="6 4" />
  <text x="408" y="320" text-anchor="middle" font-size="13" font-weight="700" fill="#0f172a" font-family="system-ui, sans-serif">Shared Blackboard &amp; Artifact State Store</text>
  <text x="408" y="339" text-anchor="middle" font-size="11" fill="#475569" font-family="system-ui, sans-serif">Scoped Context · Consensus Scores · Hop Budgets · Trace IDs</text>

  <!-- HITL Gate -->
  <rect x="660" y="132" width="164" height="94" rx="12" fill="#fffbeb" stroke="#b45309" stroke-width="2.2" />
  <text x="742" y="164" text-anchor="middle" font-size="13.5" font-weight="700" fill="#b45309" font-family="system-ui, sans-serif">HITL Gate</text>
  <text x="742" y="183" text-anchor="middle" font-size="11" fill="#0f172a" font-family="system-ui, sans-serif">input_required Pause</text>
  <text x="742" y="200" text-anchor="middle" font-size="11" fill="#0f172a" font-family="system-ui, sans-serif">Circuit Breaker Check</text>
  <text x="742" y="216" text-anchor="middle" font-size="10.5" fill="#475569" font-family="system-ui, sans-serif">Approve / Reject / Resume</text>

  <!-- Final Output -->
  <rect x="660" y="294" width="164" height="62" rx="10" fill="#ecfdf5" stroke="#15803d" stroke-width="2" />
  <text x="742" y="321" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d" font-family="system-ui, sans-serif">Audited Outcome</text>
  <text x="742" y="339" text-anchor="middle" font-size="11" fill="#0f172a" font-family="system-ui, sans-serif">Signed Trace &amp; Artifacts</text>

  <!-- Arrows -->
  <line x1="166" y1="179" x2="206" y2="179" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />

  <path d="M 376 154 L 426 88" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />
  <line x1="376" y1="163" x2="426" y2="163" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />
  <path d="M 376 198 L 426 238" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />

  <!-- Blackboard Read/Write Arrows -->
  <line x1="293" y1="226" x2="293" y2="290" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow-slate)" marker-start="url(#arrow-slate)" />
  <line x1="518" y1="270" x2="518" y2="290" stroke="#475569" stroke-width="1.6" marker-end="url(#arrow-slate)" marker-start="url(#arrow-slate)" />

  <!-- Specialists to HITL Gate -->
  <path d="M 606 163 L 656 175" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />
  <path d="M 606 241 L 656 196" fill="none" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />

  <!-- HITL Gate to Audited Outcome -->
  <line x1="742" y1="226" x2="742" y2="290" stroke="#0f766e" stroke-width="2" marker-end="url(#arrow-teal)" />
</svg>
"""

COMPARISON_MATRIX_ROWS: list[tuple[str, str, str]] = [
    (
        "Unit of Focus",
        "One autonomous model + prompt + toolset solving a scoped task.",
        "An orchestrated system of specialized agents, shared state, workflows, and governance.",
    ),
    (
        "Control Flow",
        "Single perception-reasoning-action loop (ReAct, Plan-and-Execute, Reflection).",
        "Multi-hop routing, supervisor delegation, hierarchical escalation, peer debate, and handoffs.",
    ),
    (
        "Memory & State",
        "Local working scratchpad plus episodic/semantic retrieval for one context window.",
        "Shared blackboard stores, scoped per-agent context windows, and durable workflow checkpoints.",
    ),
    (
        "Tooling & Protocols",
        "Vertical agent-to-tool contracts (JSON Schema function calling, MCP tools/resources).",
        "Horizontal agent-to-agent interoperability (A2A Agent Cards, task lifecycle, artifact exchange).",
    ),
    (
        "Adaptability",
        "Adapts within a single trajectory via tool retries and self-critique.",
        "Re-routes across agents on timeouts, resolves rejections, and converges via consensus scoring.",
    ),
    (
        "Coordination",
        "None required—one coordinator/actor owns every step.",
        "Explicit handoff contracts, critique/veto roles, consensus thresholds, and HITL gates.",
    ),
    (
        "Failure Modes",
        "Tool schema errors, infinite single-agent loops, context bloat, unsafe tool calls.",
        "Cascading hallucinations across hops, agent chatter loops, indirect prompt injection, coordination latency.",
    ),
    (
        "Ideal Use Cases",
        "Code assistance, focused ticket triage, document Q&A, bounded research queries.",
        "Cross-functional enterprise workflows, high-stakes compliance reviews, multi-perspective synthesis.",
    ),
]

HOME_CONTENT = {
    "tier_badge": "Overview",
    "hero_title": "Agentic AI: Designing Resilient Multi-Agent Systems",
    "hero_lead": (
        "Explore how software moves beyond single-agent tool loops into coordinated systems "
        "that decompose long-horizon goals, route work across specialists, negotiate consensus, "
        "and enforce Human-in-the-Loop governance."
    ),
    "distinction_callout_html": DISTINCTION_CALLOUT_HTML,
}

FOUNDATIONS_CONTENT = {
    "tier_badge": "Beginner",
    "hero_title": "Foundations of Agentic AI",
    "hero_lead": (
        "Start with clear mental models: what makes a software architecture 'agentic', "
        "how it builds on individual AI Agents, and why complex work requires teams instead of solo generalists."
    ),
    "distinction_callout_html": DISTINCTION_CALLOUT_HTML,
}

ARCHITECTURE_CONTENT = {
    "tier_badge": "Intermediate",
    "hero_title": "Multi-Agent Topologies & Shared State",
    "hero_lead": (
        "Move from concepts to system structure: examine Supervisor routing, Hierarchical teams, "
        "Peer-to-Peer Debate, Shared Blackboards, and Dynamic Handoffs."
    ),
    "diagram_svg": ARCHITECTURE_DIAGRAM_SVG,
}

WORKFLOWS_CONTENT = {
    "tier_badge": "Interactive Lab",
    "hero_title": "Agentic AI Simulation Lab",
    "hero_lead": (
        "Experiment with deterministic local simulations of Supervisor Delegation, Multi-Agent "
        "Debate & Consensus, and HITL Circuit Breaker pipelines. Trigger failures and inspect full traces."
    ),
}

PATTERNS_CONTENT = {
    "tier_badge": "Professional",
    "hero_title": "Production Patterns, A2A & Resilience",
    "hero_lead": (
        "Master the engineering trade-offs of distributed agentic systems: Agent-to-Agent (A2A) "
        "contracts, Human-in-the-Loop pause/resume gates, cascading failure defenses, and evaluation."
    ),
}

COMPARE_CONTENT = {
    "tier_badge": "Comparison",
    "hero_title": "AI Agents vs. Agentic AI: Side-by-Side",
    "hero_lead": (
        "Compare single-agent components against multi-agent systems across eight architectural "
        "dimensions, then score your own workload to pick the right paradigm."
    ),
}
