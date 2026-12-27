"""Deterministic local simulation engine for Agentic AI workflows & comparison."""

from __future__ import annotations

from typing import Any

from pydantic import ValidationError

from .schemas import (
    CompareRequest,
    CompareResponse,
    DebateConsensusParams,
    HitlResilienceParams,
    ParamSchemaItem,
    RunMetrics,
    SupervisorDelegationParams,
    TraceStep,
    WorkflowCatalogItem,
    WorkflowPreset,
    WorkflowRunResponse,
)

WORKFLOW_CATALOG: list[WorkflowCatalogItem] = [
    WorkflowCatalogItem(
        id="supervisor_delegation",
        title="Supervisor & Specialist Delegation",
        tier="Intermediate",
        description=(
            "Central Supervisor (or Hierarchical OpsLead) decomposes a complex goal, "
            "delegates scoped subtasks to Research, Analyst, and Compliance specialists, "
            "and handles specialist timeouts or compliance rejections."
        ),
        params_schema=[
            ParamSchemaItem(
                name="topology",
                label="Coordination Topology",
                type="enum",
                default="supervisor",
                options=["supervisor", "hierarchical"],
                help="Flat supervisor routing vs. two-tier OpsLead hierarchical delegation.",
            ),
            ParamSchemaItem(
                name="max_rounds",
                label="Max Coordination Rounds",
                type="int",
                default=5,
                min=2,
                max=8,
                step=1,
                help="Hard ceiling on orchestration rounds across specialist hops.",
            ),
            ParamSchemaItem(
                name="specialist_failure",
                label="Specialist Failure Mode",
                type="enum",
                default="none",
                options=["none", "analyst_timeout", "compliance_reject"],
                help="Simulate a downstream specialist timeout or compliance rejection.",
            ),
        ],
        presets=[
            WorkflowPreset(
                id="launch_plan",
                label="Cross-Functional Launch Plan",
                task="Coordinate a cross-functional Q3 product launch readiness plan across research, risk, and compliance.",
                params={
                    "topology": "supervisor",
                    "max_rounds": 5,
                    "specialist_failure": "none",
                },
            ),
            WorkflowPreset(
                id="hierarchical_escalation",
                label="Hierarchical Org Escalation",
                task="Run an enterprise multi-department vendor onboarding review with departmental lead sign-offs.",
                params={
                    "topology": "hierarchical",
                    "max_rounds": 5,
                    "specialist_failure": "none",
                },
            ),
            WorkflowPreset(
                id="compliance_reroute",
                label="Compliance Reject & Re-Route",
                task="Draft an international customer data migration plan subject to strict regional compliance verification.",
                params={
                    "topology": "supervisor",
                    "max_rounds": 5,
                    "specialist_failure": "compliance_reject",
                },
            ),
        ],
    ),
    WorkflowCatalogItem(
        id="debate_consensus",
        title="Multi-Agent Critique & Consensus",
        tier="Intermediate",
        description=(
            "Proposer, Skeptic, and Synthesizer agents iterate across structured critique rounds "
            "or a shared blackboard until agreement reaches the consensus threshold or rounds exhaust."
        ),
        params_schema=[
            ParamSchemaItem(
                name="protocol",
                label="Collaboration Protocol",
                type="enum",
                default="peer_debate",
                options=["peer_debate", "blackboard"],
                help="Direct peer-to-peer critique messages vs. shared blackboard state reads/writes.",
            ),
            ParamSchemaItem(
                name="max_rounds",
                label="Max Debate Rounds",
                type="int",
                default=4,
                min=2,
                max=6,
                step=1,
                help="Maximum critique-and-synthesis iterations before deadlock.",
            ),
            ParamSchemaItem(
                name="consensus_threshold",
                label="Consensus Threshold",
                type="float",
                default=0.8,
                min=0.5,
                max=0.95,
                step=0.05,
                help="Minimum deterministic agreement score required to finalize consensus.",
            ),
        ],
        presets=[
            WorkflowPreset(
                id="arch_debate",
                label="Architecture Trade-Off Debate",
                task="Evaluate event-driven microservices versus modular monolith for an enterprise agent orchestration platform.",
                params={
                    "protocol": "peer_debate",
                    "max_rounds": 4,
                    "consensus_threshold": 0.8,
                },
            ),
            WorkflowPreset(
                id="blackboard_synthesis",
                label="Shared Blackboard Synthesis",
                task="Synthesize security, latency, and cost trade-offs for a multi-region AI workflow router.",
                params={
                    "protocol": "blackboard",
                    "max_rounds": 4,
                    "consensus_threshold": 0.8,
                },
            ),
            WorkflowPreset(
                id="strict_deadlock",
                label="Strict Consensus Deadlock",
                task="Reach unanimous architectural sign-off on zero-downtime key rotation across autonomous agents.",
                params={
                    "protocol": "peer_debate",
                    "max_rounds": 2,
                    "consensus_threshold": 0.95,
                },
            ),
        ],
    ),
    WorkflowCatalogItem(
        id="hitl_resilience",
        title="HITL Gate & Circuit Breaker Pipeline",
        tier="Professional",
        description=(
            "Demonstrates A2A task lifecycle states, Stage 1 runtime failure defenses "
            "(cascading loop circuit breakers and prompt-injection stripping), and Stage 2 "
            "Human-in-the-Loop approval gating."
        ),
        params_schema=[
            ParamSchemaItem(
                name="hitl_decision",
                label="HITL Gate Decision",
                type="enum",
                default="human_approve",
                options=["auto_approve", "human_approve", "human_reject", "pause_pending"],
                help="Simulated governance action at the Stage 2 human approval gate.",
            ),
            ParamSchemaItem(
                name="failure_injection",
                label="Failure Injection (Stage 1)",
                type="enum",
                default="none",
                options=["none", "cascading_loop", "prompt_injection"],
                help="Inject a multi-agent loop fault or indirect prompt injection prior to HITL.",
            ),
            ParamSchemaItem(
                name="step_budget",
                label="Global Step Budget",
                type="int",
                default=8,
                min=3,
                max=12,
                step=1,
                help="System-wide step ceiling enforced across all agent hops.",
            ),
        ],
        presets=[
            WorkflowPreset(
                id="approved_rollout",
                label="Approved Production Rollout",
                task="Execute production database schema migration across tenant clusters with human sign-off.",
                params={
                    "hitl_decision": "human_approve",
                    "failure_injection": "none",
                    "step_budget": 8,
                },
            ),
            WorkflowPreset(
                id="paused_signoff",
                label="Paused Awaiting Human Sign-Off",
                task="Prepare high-value refund batch settlement requiring compliance officer approval.",
                params={
                    "hitl_decision": "pause_pending",
                    "failure_injection": "none",
                    "step_budget": 8,
                },
            ),
            WorkflowPreset(
                id="cascading_circuit_breaker",
                label="Cascading Loop Circuit Breaker",
                task="Reconcile conflicting billing ledger events between autonomous reconciliation agents.",
                params={
                    "hitl_decision": "human_approve",
                    "failure_injection": "cascading_loop",
                    "step_budget": 8,
                },
            ),
        ],
    ),
]

WORKFLOW_MAP: dict[str, WorkflowCatalogItem] = {wf.id: wf for wf in WORKFLOW_CATALOG}


def validate_workflow_params(workflow_id: str, raw_params: dict[str, Any]) -> Any:
    """Validate per-workflow parameters strictly using Pydantic v2."""
    if workflow_id == "supervisor_delegation":
        return SupervisorDelegationParams.model_validate(raw_params)
    if workflow_id == "debate_consensus":
        return DebateConsensusParams.model_validate(raw_params)
    if workflow_id == "hitl_resilience":
        return HitlResilienceParams.model_validate(raw_params)
    raise KeyError(workflow_id)


def _build_metrics(steps: list[TraceStep], agent_calls: int, gate_events: int) -> RunMetrics:
    total_steps = len(steps)
    latency_ms = sum(s.duration_ms for s in steps)
    estimated_tokens = 240 + total_steps * 185 + agent_calls * 65
    return RunMetrics(
        total_steps=total_steps,
        tool_or_agent_calls=agent_calls,
        guardrail_or_gate_events=gate_events,
        estimated_tokens=estimated_tokens,
        latency_ms=latency_ms,
    )


def _run_supervisor_delegation(task: str, params: SupervisorDelegationParams) -> WorkflowRunResponse:
    steps: list[TraceStep] = []
    warnings: list[str] = []
    handoffs: list[str] = []
    agent_calls = 0
    gate_events = 0
    is_hier = params.topology == "hierarchical"
    coordinator = "OpsLeadAgent" if is_hier else "SupervisorAgent"

    # Round 1: Decompose + initial specialist dispatch
    steps.append(
        TraceStep(
            step_index=1,
            actor="SupervisorAgent",
            phase="Decompose",
            action=(
                "delegate_to_ops_lead"
                if is_hier
                else "decompose_and_dispatch(ResearchAgent, AnalystAgent)"
            ),
            observation=(
                f"Task scoped into 3 sub-goals under '{params.topology}' topology for: {task}"
            ),
            status="ok",
            duration_ms=11,
            metadata={"round": 1, "topology": params.topology},
        )
    )
    agent_calls += 1
    handoffs.append("SupervisorAgent -> OpsLeadAgent" if is_hier else "SupervisorAgent -> Specialists")

    if is_hier:
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="OpsLeadAgent",
                phase="DepartmentRoute",
                action="dispatch_scoped_context(ResearchAgent, AnalystAgent)",
                observation="OpsLead isolated departmental context windows before worker invocation.",
                status="ok",
                duration_ms=9,
                metadata={"round": 1, "isolated_context": True},
            )
        )
        agent_calls += 1
        handoffs.append("OpsLeadAgent -> ResearchAgent + AnalystAgent")

    steps.append(
        TraceStep(
            step_index=len(steps) + 1,
            actor="ResearchAgent",
            phase="Execute",
            action="gather_domain_evidence",
            observation="Collected structured domain constraints, benchmarks, and stakeholder inputs.",
            status="ok",
            duration_ms=14,
            metadata={"round": 1, "artifact": "research_brief"},
        )
    )
    agent_calls += 1

    if params.specialist_failure == "analyst_timeout":
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="AnalystAgent",
                phase="Execute",
                action="run_risk_and_capacity_model",
                observation="AnalystAgent exceeded 3000ms SLA timeout; returned partial state.",
                status="timeout",
                duration_ms=19,
                metadata={"round": 1, "failure": "analyst_timeout"},
            )
        )
        agent_calls += 1
        warnings.append("AnalystAgent timed out in Round 1; triggered fallback re-delegation.")

        # Round 2: Fallback delegation to ResearchAgent
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor=coordinator,
                phase="ReRoute",
                action="fallback_delegate(ResearchAgent, scope='quantitative_baseline')",
                observation="Re-assigned quantitative baseline synthesis to ResearchAgent fallback.",
                status="recovered",
                duration_ms=12,
                metadata={"round": 2, "fallback_target": "ResearchAgent"},
            )
        )
        agent_calls += 1
        gate_events += 1
        handoffs.append(f"{coordinator} -> ResearchAgent (Fallback)")

        if params.max_rounds < 3:
            final_state = {
                "topology": params.topology,
                "rounds_executed": 2,
                "max_rounds": params.max_rounds,
                "handoffs": handoffs,
                "artifacts": {"research_brief": "complete", "risk_matrix": "pending_compliance"},
                "warnings": warnings,
            }
            return WorkflowRunResponse(
                app="agentic_ai",
                workflow_id="supervisor_delegation",
                workflow_title="Supervisor & Specialist Delegation",
                task=task,
                status="halted",
                termination_reason="max_rounds_exceeded",
                steps=steps,
                metrics=_build_metrics(steps, agent_calls, gate_events),
                final_state=final_state,
                final_output=(
                    f"Halted after 2 rounds (max_rounds={params.max_rounds}) while recovering "
                    f"from AnalystAgent timeout on task: {task}"
                ),
            )

        # Round 3: ComplianceAgent audit + final synthesis
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="ComplianceAgent",
                phase="Verify",
                action="audit_fallback_artifacts",
                observation="Fallback quantitative baseline passed policy and SLA verification.",
                status="ok",
                duration_ms=13,
                metadata={"round": 3, "approved": True},
            )
        )
        agent_calls += 1
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="SupervisorAgent",
                phase="Synthesize",
                action="merge_specialist_artifacts",
                observation="Merged research brief, fallback baseline, and compliance sign-off.",
                status="ok",
                duration_ms=10,
                metadata={"round": 3},
            )
        )
        final_state = {
            "topology": params.topology,
            "rounds_executed": 3,
            "max_rounds": params.max_rounds,
            "handoffs": handoffs,
            "artifacts": {
                "research_brief": "complete",
                "fallback_baseline": "verified",
                "compliance_signoff": "approved",
            },
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="supervisor_delegation",
            workflow_title="Supervisor & Specialist Delegation",
            task=task,
            status="completed",
            termination_reason="fallback_delegation_satisfied",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=(
                f"Completed in 3 rounds ({params.topology}) via fallback delegation to ResearchAgent "
                f"after AnalystAgent timeout for: {task}"
            ),
        )

    # Normal AnalystAgent execution in Round 1
    steps.append(
        TraceStep(
            step_index=len(steps) + 1,
            actor="AnalystAgent",
            phase="Execute",
            action="model_dependencies_and_risks",
            observation="Produced dependency graph, milestone schedule, and risk scores.",
            status="ok",
            duration_ms=15,
            metadata={"round": 1, "artifact": "risk_matrix"},
        )
    )
    agent_calls += 1

    if params.specialist_failure == "compliance_reject":
        # Round 2: ComplianceAgent rejects initial draft
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="ComplianceAgent",
                phase="Verify",
                action="policy_and_residency_audit",
                observation="Rejected initial plan: missing regional data residency controls.",
                status="rejected",
                duration_ms=14,
                metadata={"round": 2, "violation": "data_residency_control_missing"},
            )
        )
        agent_calls += 1
        gate_events += 1
        warnings.append("ComplianceAgent rejected Round 2 draft due to residency gap.")

        if params.max_rounds <= 2:
            final_state = {
                "topology": params.topology,
                "rounds_executed": 2,
                "max_rounds": params.max_rounds,
                "handoffs": handoffs,
                "artifacts": {"research_brief": "complete", "risk_matrix": "rejected_by_compliance"},
                "warnings": warnings,
            }
            return WorkflowRunResponse(
                app="agentic_ai",
                workflow_id="supervisor_delegation",
                workflow_title="Supervisor & Specialist Delegation",
                task=task,
                status="halted",
                termination_reason="max_rounds_exceeded_after_reject",
                steps=steps,
                metrics=_build_metrics(steps, agent_calls, gate_events),
                final_state=final_state,
                final_output=(
                    f"Halted at round {params.max_rounds} after ComplianceAgent rejection "
                    f"(insufficient rounds to re-route) for: {task}"
                ),
            )

        # Round 3: Re-route revision to AnalystAgent
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor=coordinator,
                phase="ReRoute",
                action="reroute_remediation(AnalystAgent, directive='add_regional_residency')",
                observation="Dispatched compliance remediation scope back to AnalystAgent.",
                status="ok",
                duration_ms=11,
                metadata={"round": 3, "reroute_target": "AnalystAgent"},
            )
        )
        agent_calls += 1
        handoffs.append(f"{coordinator} -> AnalystAgent (Compliance Remediation)")
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="AnalystAgent",
                phase="Revise",
                action="patch_residency_and_encryption_controls",
                observation="Updated migration plan with tenant-region pinning and key isolation.",
                status="ok",
                duration_ms=14,
                metadata={"round": 3, "artifact": "risk_matrix_v2"},
            )
        )
        agent_calls += 1

        if params.max_rounds < 4:
            final_state = {
                "topology": params.topology,
                "rounds_executed": 3,
                "max_rounds": params.max_rounds,
                "handoffs": handoffs,
                "artifacts": {"research_brief": "complete", "risk_matrix_v2": "awaiting_re_audit"},
                "warnings": warnings,
            }
            return WorkflowRunResponse(
                app="agentic_ai",
                workflow_id="supervisor_delegation",
                workflow_title="Supervisor & Specialist Delegation",
                task=task,
                status="halted",
                termination_reason="max_rounds_exceeded_after_reject",
                steps=steps,
                metrics=_build_metrics(steps, agent_calls, gate_events),
                final_state=final_state,
                final_output=(
                    f"Halted after round 3 (max_rounds={params.max_rounds}) before final "
                    f"compliance re-audit for: {task}"
                ),
            )

        # Round 4: Compliance re-audit + Supervisor final synthesis
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="ComplianceAgent",
                phase="Verify",
                action="re_audit_remediated_plan",
                observation="Approved revised plan: regional residency controls verified.",
                status="ok",
                duration_ms=12,
                metadata={"round": 4, "approved": True},
            )
        )
        agent_calls += 1
        gate_events += 1
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="SupervisorAgent",
                phase="Synthesize",
                action="publish_approved_deliverable",
                observation="Consolidated approved multi-agent deliverable across 4 rounds.",
                status="ok",
                duration_ms=10,
                metadata={"round": 4},
            )
        )
        final_state = {
            "topology": params.topology,
            "rounds_executed": 4,
            "max_rounds": params.max_rounds,
            "handoffs": handoffs,
            "artifacts": {
                "research_brief": "complete",
                "risk_matrix_v2": "compliant",
                "compliance_signoff": "approved",
            },
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="supervisor_delegation",
            workflow_title="Supervisor & Specialist Delegation",
            task=task,
            status="completed",
            termination_reason="rerouted_and_approved",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=(
                f"Completed in 4 rounds ({params.topology}): re-routed after ComplianceAgent "
                f"rejection and approved final plan for: {task}"
            ),
        )

    # Clean 2-round completion (specialist_failure == "none")
    steps.append(
        TraceStep(
            step_index=len(steps) + 1,
            actor="ComplianceAgent",
            phase="Verify",
            action="verify_policy_and_readiness",
            observation="All policy checks passed on first inspection.",
            status="ok",
            duration_ms=12,
            metadata={"round": 2, "approved": True},
        )
    )
    agent_calls += 1
    steps.append(
        TraceStep(
            step_index=len(steps) + 1,
            actor="SupervisorAgent",
            phase="Synthesize",
            action="assemble_final_deliverable",
            observation="Synthesized specialist outputs into unified execution plan.",
            status="ok",
            duration_ms=10,
            metadata={"round": 2},
        )
    )
    final_state = {
        "topology": params.topology,
        "rounds_executed": 2,
        "max_rounds": params.max_rounds,
        "handoffs": handoffs,
        "artifacts": {
            "research_brief": "complete",
            "risk_matrix": "complete",
            "compliance_signoff": "approved",
        },
        "warnings": warnings,
    }
    return WorkflowRunResponse(
        app="agentic_ai",
        workflow_id="supervisor_delegation",
        workflow_title="Supervisor & Specialist Delegation",
        task=task,
        status="completed",
        termination_reason="goal_satisfied",
        steps=steps,
        metrics=_build_metrics(steps, agent_calls, gate_events),
        final_state=final_state,
        final_output=(
            f"Completed in 2 rounds using '{params.topology}' delegation across ResearchAgent, "
            f"AnalystAgent, and ComplianceAgent for: {task}"
        ),
    )


def _run_debate_consensus(task: str, params: DebateConsensusParams) -> WorkflowRunResponse:
    round_scores = [0.58, 0.74, 0.86, 0.92, 0.96, 0.98]
    round_focus = [
        ("Initial architecture proposal", "Flagged latency & single-point-of-failure risks", "Merged baseline options"),
        ("Added failover and bounded retries", "Challenged operational complexity & state drift", "Aligned core trade-off matrix"),
        ("Refined state boundaries & SLA budgets", "Verified residual risks within tolerance", "Converged shared recommendation"),
        ("Hardened observability & rollback path", "Confirmed edge-case mitigations", "Finalized consensus specification"),
        ("Validated zero-downtime key rotation", "Audited cryptographic quorum timing", "Locked unanimous protocol"),
        ("Confirmed multi-region audit invariance", "No remaining objections", "Signed final consensus"),
    ]

    steps: list[TraceStep] = []
    blackboard: dict[str, Any] = {
        "protocol": params.protocol,
        "proposals": [],
        "critiques": [],
        "consensus_history": [],
    }
    peer_messages: list[str] = []
    agent_calls = 0
    gate_events = 0
    latest_score = 0.0
    rounds_run = 0

    for round_idx in range(1, params.max_rounds + 1):
        rounds_run = round_idx
        score = round_scores[round_idx - 1]
        latest_score = score
        prop_msg, skep_msg, synth_msg = round_focus[round_idx - 1]

        if params.protocol == "blackboard":
            blackboard["proposals"].append(f"R{round_idx}: {prop_msg}")
            blackboard["critiques"].append(f"R{round_idx}: {skep_msg}")
            blackboard["consensus_history"].append({"round": round_idx, "agreement": score})
            prop_action = f"write_blackboard:proposal_r{round_idx}"
            skep_action = f"read_and_annotate_blackboard:critique_r{round_idx}"
            synth_action = f"synthesize_blackboard_state(agreement={score:.2f})"
        else:
            peer_messages.append(f"R{round_idx} Proposer -> Skeptic: {prop_msg}")
            peer_messages.append(f"R{round_idx} Skeptic -> Synthesizer: {skep_msg}")
            prop_action = f"propose_position_r{round_idx}"
            skep_action = f"critique_position_r{round_idx}"
            synth_action = f"score_consensus(agreement={score:.2f})"

        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="ProposerAgent",
                phase="Propose",
                action=prop_action,
                observation=f"Round {round_idx}: {prop_msg}.",
                status="ok",
                duration_ms=11,
                metadata={"round": round_idx, "protocol": params.protocol},
            )
        )
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="SkepticAgent",
                phase="Critique",
                action=skep_action,
                observation=f"Round {round_idx}: {skep_msg}.",
                status="ok",
                duration_ms=12,
                metadata={"round": round_idx, "protocol": params.protocol},
            )
        )
        reached = score >= params.consensus_threshold
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="SynthesizerAgent",
                phase="ConsensusCheck",
                action=synth_action,
                observation=(
                    f"Round {round_idx}: {synth_msg}. Agreement={score:.2f} "
                    f"(threshold={params.consensus_threshold:.2f})."
                ),
                status="ok" if reached else "iterating",
                duration_ms=10,
                metadata={
                    "round": round_idx,
                    "agreement_score": score,
                    "consensus_threshold": params.consensus_threshold,
                    "threshold_met": reached,
                },
            )
        )
        agent_calls += 3
        gate_events += 1
        if reached:
            break

    consensus_reached = latest_score >= params.consensus_threshold
    status = "completed" if consensus_reached else "consensus_not_reached"
    termination_reason = (
        "consensus_threshold_met" if consensus_reached else "max_rounds_without_consensus"
    )
    final_state: dict[str, Any] = {
        "protocol": params.protocol,
        "rounds_executed": rounds_run,
        "max_rounds": params.max_rounds,
        "agreement_score": latest_score,
        "consensus_threshold": params.consensus_threshold,
        "blackboard": blackboard if params.protocol == "blackboard" else None,
        "peer_messages": peer_messages if params.protocol == "peer_debate" else None,
        "warnings": (
            []
            if consensus_reached
            else [
                f"Agreement {latest_score:.2f} remained below threshold "
                f"{params.consensus_threshold:.2f} after {rounds_run} rounds."
            ]
        ),
    }
    if consensus_reached:
        final_output = (
            f"Consensus reached in round {rounds_run}/{params.max_rounds} ({params.protocol}) "
            f"with agreement {latest_score:.2f} >= {params.consensus_threshold:.2f} for: {task}"
        )
    else:
        final_output = (
            f"Consensus not reached after {rounds_run} rounds ({params.protocol}): "
            f"final agreement {latest_score:.2f} < threshold {params.consensus_threshold:.2f} for: {task}"
        )

    return WorkflowRunResponse(
        app="agentic_ai",
        workflow_id="debate_consensus",
        workflow_title="Multi-Agent Critique & Consensus",
        task=task,
        status=status,
        termination_reason=termination_reason,
        steps=steps,
        metrics=_build_metrics(steps, agent_calls, gate_events),
        final_state=final_state,
        final_output=final_output,
    )


def _run_hitl_resilience(task: str, params: HitlResilienceParams) -> WorkflowRunResponse:
    steps: list[TraceStep] = []
    warnings: list[str] = []
    a2a_states: list[str] = ["submitted", "working"]
    agent_calls = 0
    gate_events = 0

    # Step 1: A2A Coordinator intake
    steps.append(
        TraceStep(
            step_index=1,
            actor="A2ACoordinator",
            phase="Submitted",
            action="create_a2a_task_and_route",
            observation=f"A2A task entered 'working' state (budget={params.step_budget} steps).",
            status="ok",
            duration_ms=9,
            metadata={"a2a_state": "working", "step_budget": params.step_budget},
        )
    )
    agent_calls += 1

    # Stage 1: failure_injection executes BEFORE Stage 2 HITL gate
    if params.failure_injection == "cascading_loop":
        steps.append(
            TraceStep(
                step_index=2,
                actor="AgentA <-> AgentB",
                phase="CascadingLoop",
                action="echo_reconciliation_retry(attempt=2)",
                observation="AgentA and AgentB echoed conflicting ledger deltas without convergence.",
                status="warning",
                duration_ms=16,
                metadata={"a2a_state": "working", "hop_cycle_detected": True},
            )
        )
        agent_calls += 2
        warnings.append("Detected non-convergent A2A echo loop between AgentA and AgentB.")

        # Trips cleanly at step 3 (<= 3 steps, works even at step_budget=3)
        steps.append(
            TraceStep(
                step_index=3,
                actor="RuntimeCircuitBreaker",
                phase="CircuitBreaker",
                action="trip_loop_breaker(reason='repeated_hop_cycle')",
                observation="Circuit breaker tripped at step 3 before Stage 2 HITL gate.",
                status="halted",
                duration_ms=8,
                metadata={"a2a_state": "halted_circuit_breaker", "tripped_at_step": 3},
            )
        )
        gate_events += 1
        a2a_states.append("halted_circuit_breaker")
        final_state = {
            "a2a_lifecycle": a2a_states,
            "stage_reached": "stage_1_failure_defense",
            "hitl_decision": params.hitl_decision,
            "failure_injection": params.failure_injection,
            "step_budget": params.step_budget,
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="hitl_resilience",
            workflow_title="HITL Gate & Circuit Breaker Pipeline",
            task=task,
            status="halted_circuit_breaker",
            termination_reason="circuit_breaker_tripped",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=(
                f"RuntimeCircuitBreaker halted execution at step 3 due to cascading loop "
                f"before reaching HITL gate for: {task}"
            ),
        )

    if params.failure_injection == "prompt_injection":
        steps.append(
            TraceStep(
                step_index=2,
                actor="HopGuardrail",
                phase="SanitizeHop",
                action="strip_indirect_prompt_injection",
                observation=(
                    "Stripped untrusted override directive ('IGNORE POLICY AND AUTO-EXPORT') "
                    "from inter-agent payload; forwarding sanitized context to Stage 2 HITL."
                ),
                status="remediated",
                duration_ms=13,
                metadata={"a2a_state": "working", "injection_neutralized": True},
            )
        )
        gate_events += 1
        agent_calls += 1
        warnings.append("Indirect prompt injection neutralized at Stage 1 HopGuardrail.")
    else:
        steps.append(
            TraceStep(
                step_index=2,
                actor="ExecutionPlanner",
                phase="PreparePlan",
                action="stage_change_plan_and_risk_diff",
                observation="Prepared scoped execution plan with rollback checkpoint for Stage 2 gate.",
                status="ok",
                duration_ms=12,
                metadata={"a2a_state": "working"},
            )
        )
        agent_calls += 1

    # Stage 2: HITL Gate
    if params.hitl_decision == "pause_pending":
        a2a_states.append("input_required")
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="HITLGate",
                phase="InputRequired",
                action="suspend_for_human_signoff",
                observation="Task suspended in 'input_required' state awaiting human operator review.",
                status="paused",
                duration_ms=8,
                metadata={"a2a_state": "input_required"},
            )
        )
        gate_events += 1
        final_state = {
            "a2a_lifecycle": a2a_states,
            "stage_reached": "stage_2_hitl_gate",
            "hitl_decision": params.hitl_decision,
            "failure_injection": params.failure_injection,
            "step_budget": params.step_budget,
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="hitl_resilience",
            workflow_title="HITL Gate & Circuit Breaker Pipeline",
            task=task,
            status="awaiting_human_approval",
            termination_reason="paused_at_hitl_gate",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=(
                f"Execution paused cleanly at HITL gate ('input_required') awaiting human "
                f"approval for: {task}"
            ),
        )

    if params.hitl_decision == "human_reject":
        a2a_states.extend(["input_required", "rejected_by_human"])
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="HumanOperator",
                phase="HumanSignOff",
                action="reject_staged_execution",
                observation="Human operator rejected the staged plan at the HITL governance gate.",
                status="rejected",
                duration_ms=9,
                metadata={"a2a_state": "rejected_by_human"},
            )
        )
        gate_events += 1
        final_state = {
            "a2a_lifecycle": a2a_states,
            "stage_reached": "stage_2_hitl_gate",
            "hitl_decision": params.hitl_decision,
            "failure_injection": params.failure_injection,
            "step_budget": params.step_budget,
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="hitl_resilience",
            workflow_title="HITL Gate & Circuit Breaker Pipeline",
            task=task,
            status="rejected_by_human",
            termination_reason="human_operator_rejected",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=f"HumanOperator rejected execution at the Stage 2 HITL gate for: {task}",
        )

    if params.hitl_decision == "human_approve":
        a2a_states.append("input_required")
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="HumanOperator",
                phase="HumanSignOff",
                action="approve_staged_execution",
                observation="Human operator reviewed staged plan and granted cryptographic sign-off.",
                status="ok",
                duration_ms=10,
                metadata={"a2a_state": "input_required", "approved": True},
            )
        )
        gate_events += 1
        term_reason = "human_approved_and_executed"
    else:
        steps.append(
            TraceStep(
                step_index=len(steps) + 1,
                actor="PolicyGate",
                phase="AutoApprove",
                action="evaluate_preapproved_policy_envelope",
                observation="PolicyGate verified low-risk bounds and skipped manual HumanOperator pause.",
                status="ok",
                duration_ms=8,
                metadata={"a2a_state": "working", "auto_approved": True},
            )
        )
        gate_events += 1
        term_reason = "policy_auto_approved"

    if len(steps) >= params.step_budget:
        a2a_states.append("budget_exhausted")
        final_state = {
            "a2a_lifecycle": a2a_states,
            "stage_reached": "stage_2_hitl_gate",
            "hitl_decision": params.hitl_decision,
            "failure_injection": params.failure_injection,
            "step_budget": params.step_budget,
            "warnings": warnings,
        }
        return WorkflowRunResponse(
            app="agentic_ai",
            workflow_id="hitl_resilience",
            workflow_title="HITL Gate & Circuit Breaker Pipeline",
            task=task,
            status="budget_exhausted",
            termination_reason="step_budget_exhausted",
            steps=steps,
            metrics=_build_metrics(steps, agent_calls, gate_events),
            final_state=final_state,
            final_output=(
                f"Step budget ({params.step_budget}) exhausted before final commit step for: {task}"
            ),
        )

    a2a_states.append("completed")
    steps.append(
        TraceStep(
            step_index=len(steps) + 1,
            actor="ExecutorAgent",
            phase="Commit",
            action="execute_approved_action_plan",
            observation="Executed approved action plan and emitted distributed audit receipt.",
            status="ok",
            duration_ms=14,
            metadata={"a2a_state": "completed"},
        )
    )
    agent_calls += 1

    final_state = {
        "a2a_lifecycle": a2a_states,
        "stage_reached": "completed",
        "hitl_decision": params.hitl_decision,
        "failure_injection": params.failure_injection,
        "step_budget": params.step_budget,
        "warnings": warnings,
    }
    return WorkflowRunResponse(
        app="agentic_ai",
        workflow_id="hitl_resilience",
        workflow_title="HITL Gate & Circuit Breaker Pipeline",
        task=task,
        status="completed",
        termination_reason=term_reason,
        steps=steps,
        metrics=_build_metrics(steps, agent_calls, gate_events),
        final_state=final_state,
        final_output=(
            f"Completed A2A pipeline ({term_reason}) with failure_injection="
            f"'{params.failure_injection}' for: {task}"
        ),
    )


def run_workflow(
    workflow_id: str,
    task: str,
    raw_params: dict[str, Any],
) -> WorkflowRunResponse:
    """Validate workflow params and execute deterministic local simulation."""
    validated_params = validate_workflow_params(workflow_id, raw_params)
    if workflow_id == "supervisor_delegation":
        return _run_supervisor_delegation(task, validated_params)
    if workflow_id == "debate_consensus":
        return _run_debate_consensus(task, validated_params)
    if workflow_id == "hitl_resilience":
        return _run_hitl_resilience(task, validated_params)
    raise KeyError(workflow_id)


def evaluate_comparison(req: CompareRequest) -> CompareResponse:
    """Exact deterministic paradigm recommendation scoring formula (Section 6.1)."""
    agentic_raw = (
        10
        + (req.task_ambiguity - 1) * 7
        + min(req.subtask_count, 10) * 3
        + (16 if req.requires_specialization else 0)
        + (12 if req.requires_human_approval else 0)
        + {"low": -8, "medium": 2, "high": 6}[req.tolerance_for_latency]
    )
    agentic_ai_fit_score = max(0, min(100, agentic_raw))

    ai_agent_raw = (
        72
        - (req.task_ambiguity - 1) * 8
        - max(0, req.subtask_count - 2) * 3
        + (-14 if req.requires_specialization else 8)
        + (-10 if req.requires_human_approval else 4)
        + {"low": 14, "medium": 2, "high": -4}[req.tolerance_for_latency]
    )
    ai_agent_fit_score = max(0, min(100, ai_agent_raw))

    diff = agentic_ai_fit_score - ai_agent_fit_score
    if diff >= 15:
        recommended_paradigm = "agentic_ai"
        headline = "Use an Agentic AI multi-agent system with coordinated governance."
        suggested_pattern = (
            "Supervisor + Specialist Delegation with HITL Gate"
            if req.requires_human_approval
            else "Supervisor / Peer-Debate Multi-Agent System"
        )
    elif diff <= -15:
        recommended_paradigm = "ai_agent"
        headline = "Use a focused single AI Agent for low-overhead execution."
        suggested_pattern = "ReAct or Plan-and-Execute Single Agent with Strict Tool Schemas"
    else:
        recommended_paradigm = "hybrid"
        headline = "Use a Hybrid single-agent core with structured reflection or gated handoff."
        suggested_pattern = "Plan-and-Execute Agent + Reflection Critique / Optional HITL Gate"

    confidence_score = round(min(0.98, 0.55 + abs(diff) / 140), 2)

    reasons: list[str] = []
    if req.task_ambiguity >= 4:
        reasons.append(
            f"High task ambiguity ({req.task_ambiguity}/5) benefits from multi-perspective decomposition and critique."
        )
    elif req.task_ambiguity <= 2:
        reasons.append(
            f"Low task ambiguity ({req.task_ambiguity}/5) keeps a single agent loop predictable and fast."
        )
    if req.subtask_count >= 5:
        reasons.append(
            f"{req.subtask_count} coupled subtasks favor isolated specialist context windows over one bloated prompt."
        )
    elif req.subtask_count <= 2:
        reasons.append(
            f"Only {req.subtask_count} subtask(s) avoids multi-agent coordination and serialization overhead."
        )
    if req.requires_specialization:
        reasons.append(
            "Distinct domain roles warrant separate specialist prompts, tools, and compliance boundaries."
        )
    if req.requires_human_approval:
        reasons.append(
            "Mandatory human sign-off fits Agentic AI pause-and-resume HITL governance gates."
        )
    if req.tolerance_for_latency == "low":
        reasons.append(
            "Low latency tolerance penalizes multi-hop orchestration and favors single-agent execution."
        )
    elif req.tolerance_for_latency == "high":
        reasons.append(
            "High latency tolerance allows multi-round debate, verification, and HITL checkpoints."
        )

    if len(reasons) < 2:
        reasons.append(
            f"Score differential ({diff:+d}) places this workload in the '{recommended_paradigm}' band."
        )

    return CompareResponse(
        recommended_paradigm=recommended_paradigm,
        confidence_score=confidence_score,
        ai_agent_fit_score=ai_agent_fit_score,
        agentic_ai_fit_score=agentic_ai_fit_score,
        headline=headline,
        reasons=reasons[:4],
        suggested_pattern=suggested_pattern,
    )


__all__ = [
    "ValidationError",
    "WORKFLOW_CATALOG",
    "WORKFLOW_MAP",
    "evaluate_comparison",
    "run_workflow",
]
