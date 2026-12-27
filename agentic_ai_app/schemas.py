"""Strict Pydantic v2 schemas for Agentic AI Studio APIs."""

from __future__ import annotations

import math
from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictBool,
    StrictInt,
    field_validator,
)

WORKFLOW_IDS: tuple[str, ...] = (
    "supervisor_delegation",
    "debate_consensus",
    "hitl_resilience",
)


def _validate_strict_task(value: Any) -> str:
    if not isinstance(value, str):
        raise ValueError("task must be a string")
    stripped = value.strip()
    if len(stripped) < 3 or len(stripped) > 300:
        raise ValueError("task must be between 3 and 300 non-whitespace characters")
    return stripped


def _validate_strict_float(value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError("value must be a finite number (boolean and string values are not allowed)")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError("value must be finite")
    return result


class HealthResponse(BaseModel):
    status: Literal["ok"]
    app: Literal["agentic_ai"]
    mode: Literal["simulated-local"]
    version: str


class ParamSchemaItem(BaseModel):
    name: str
    label: str
    type: Literal["int", "float", "bool", "enum"]
    default: int | float | bool | str
    min: int | float | None = None
    max: int | float | None = None
    step: int | float | None = None
    options: list[str] | None = None
    help: str


class WorkflowPreset(BaseModel):
    id: str
    label: str
    task: str
    params: dict[str, Any]


class WorkflowCatalogItem(BaseModel):
    id: str
    title: str
    tier: str
    description: str
    params_schema: list[ParamSchemaItem]
    presets: list[WorkflowPreset]


class WorkflowCatalogResponse(BaseModel):
    app: Literal["agentic_ai"]
    workflows: list[WorkflowCatalogItem]


class SupervisorDelegationParams(BaseModel):
    model_config = ConfigDict(extra="forbid")

    topology: Literal["supervisor", "hierarchical"] = "supervisor"
    max_rounds: StrictInt = Field(default=5, ge=2, le=8)
    specialist_failure: Literal["none", "analyst_timeout", "compliance_reject"] = "none"


class DebateConsensusParams(BaseModel):
    model_config = ConfigDict(extra="forbid")

    protocol: Literal["peer_debate", "blackboard"] = "peer_debate"
    max_rounds: StrictInt = Field(default=4, ge=2, le=6)
    consensus_threshold: float = Field(default=0.8, ge=0.5, le=0.95)

    @field_validator("consensus_threshold", mode="before")
    @classmethod
    def _check_consensus_threshold(cls, v: Any) -> float:
        return _validate_strict_float(v)


class HitlResilienceParams(BaseModel):
    model_config = ConfigDict(extra="forbid")

    hitl_decision: Literal[
        "auto_approve", "human_approve", "human_reject", "pause_pending"
    ] = "human_approve"
    failure_injection: Literal["none", "cascading_loop", "prompt_injection"] = "none"
    step_budget: StrictInt = Field(default=8, ge=3, le=12)


class WorkflowRunRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task: str
    params: dict[str, Any] = Field(default_factory=dict)

    @field_validator("task", mode="before")
    @classmethod
    def _check_task(cls, v: Any) -> str:
        return _validate_strict_task(v)


class TraceStep(BaseModel):
    step_index: int
    actor: str
    phase: str
    action: str
    observation: str
    status: str
    duration_ms: int
    metadata: dict[str, Any] = Field(default_factory=dict)


class RunMetrics(BaseModel):
    total_steps: int
    tool_or_agent_calls: int
    guardrail_or_gate_events: int
    estimated_tokens: int
    latency_ms: int


class WorkflowRunResponse(BaseModel):
    app: Literal["agentic_ai"]
    workflow_id: str
    workflow_title: str
    task: str
    status: str
    termination_reason: str
    steps: list[TraceStep]
    metrics: RunMetrics
    final_state: dict[str, Any]
    final_output: str


class CompareRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    task_ambiguity: StrictInt = Field(ge=1, le=5)
    subtask_count: StrictInt = Field(ge=1, le=10)
    requires_specialization: StrictBool
    requires_human_approval: StrictBool
    tolerance_for_latency: Literal["low", "medium", "high"]


class CompareResponse(BaseModel):
    recommended_paradigm: Literal["ai_agent", "hybrid", "agentic_ai"]
    confidence_score: float
    ai_agent_fit_score: int
    agentic_ai_fit_score: int
    headline: str
    reasons: list[str]
    suggested_pattern: str
