"""FastAPI application for Agentic AI Studio (Port 8002)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

from fastapi import FastAPI, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import ValidationError

from . import __app_id__, __version__
from .content import (
    ARCHITECTURE_CONTENT,
    COMPARE_CONTENT,
    COMPARISON_MATRIX_ROWS,
    FOUNDATIONS_CONTENT,
    HOME_CONTENT,
    NAV_LINKS,
    PATTERNS_CONTENT,
    WORKFLOWS_CONTENT,
)
from .engine import WORKFLOW_CATALOG, WORKFLOW_MAP, evaluate_comparison, run_workflow
from .schemas import (
    WORKFLOW_IDS,
    CompareRequest,
    CompareResponse,
    HealthResponse,
    WorkflowCatalogResponse,
    WorkflowRunRequest,
    WorkflowRunResponse,
)
from .templating import render_page

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"

app = FastAPI(
    title="Agentic AI Studio",
    version=__version__,
    description="Self-contained educational showcase for system-level and multi-agent Agentic AI.",
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def _format_validation_errors(
    exc: ValidationError, *, prefix_loc: tuple[str, ...] = ()
) -> list[dict[str, Any]]:
    formatted: list[dict[str, Any]] = []
    for err in exc.errors():
        loc = list(prefix_loc) + [str(part) for part in err.get("loc", ())]
        formatted.append(
            {
                "type": err.get("type", "value_error"),
                "loc": loc,
                "msg": str(err.get("msg", "Invalid value")),
            }
        )
    return jsonable_encoder(formatted)


@app.get("/", response_class=HTMLResponse)
def page_home() -> HTMLResponse:
    return render_page(
        "home.html",
        HOME_CONTENT,
        title="Overview",
        active_path="/",
        nav_links=NAV_LINKS,
        raw_html_keys={"distinction_callout_html"},
    )


@app.get("/foundations", response_class=HTMLResponse)
def page_foundations() -> HTMLResponse:
    return render_page(
        "foundations.html",
        FOUNDATIONS_CONTENT,
        title="Foundations",
        active_path="/foundations",
        nav_links=NAV_LINKS,
        raw_html_keys={"distinction_callout_html"},
    )


@app.get("/architecture", response_class=HTMLResponse)
def page_architecture() -> HTMLResponse:
    return render_page(
        "architecture.html",
        ARCHITECTURE_CONTENT,
        title="Architecture",
        active_path="/architecture",
        nav_links=NAV_LINKS,
        raw_html_keys={"diagram_svg"},
    )


@app.get("/workflows", response_class=HTMLResponse)
def page_workflows() -> HTMLResponse:
    return render_page(
        "workflows.html",
        WORKFLOWS_CONTENT,
        title="Interactive Lab",
        active_path="/workflows",
        nav_links=NAV_LINKS,
    )


@app.get("/patterns", response_class=HTMLResponse)
def page_patterns() -> HTMLResponse:
    return render_page(
        "patterns.html",
        PATTERNS_CONTENT,
        title="Patterns",
        active_path="/patterns",
        nav_links=NAV_LINKS,
    )


@app.get("/compare", response_class=HTMLResponse)
def page_compare() -> HTMLResponse:
    rows_html_parts: list[str] = []
    for dimension, single_col, agentic_col in COMPARISON_MATRIX_ROWS:
        rows_html_parts.append(
            "<tr>"
            f'<th scope="row">{html.escape(dimension, quote=True)}</th>'
            f"<td>{html.escape(single_col, quote=True)}</td>"
            f"<td>{html.escape(agentic_col, quote=True)}</td>"
            "</tr>"
        )
    context = {
        **COMPARE_CONTENT,
        "matrix_rows_html": "\n        ".join(rows_html_parts),
    }
    return render_page(
        "compare.html",
        context,
        title="Compare",
        active_path="/compare",
        nav_links=NAV_LINKS,
        raw_html_keys={"matrix_rows_html"},
    )


@app.get("/health", response_model=HealthResponse)
def api_health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        app=__app_id__,
        mode="simulated-local",
        version=__version__,
    )


@app.get("/api/workflows", response_model=WorkflowCatalogResponse)
def api_workflows() -> WorkflowCatalogResponse:
    return WorkflowCatalogResponse(
        app=__app_id__,
        workflows=WORKFLOW_CATALOG,
    )


@app.post("/api/workflows/{workflow_id}/run", response_model=WorkflowRunResponse)
async def api_run_workflow(workflow_id: str, request: Request) -> JSONResponse | WorkflowRunResponse:
    if workflow_id not in WORKFLOW_MAP:
        return JSONResponse(
            status_code=404,
            content={
                "detail": f"Unknown workflow_id: {workflow_id}",
                "available_workflows": list(WORKFLOW_IDS),
            },
        )

    try:
        raw_body = await request.json()
    except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
        return JSONResponse(
            status_code=422,
            content={
                "detail": [
                    {
                        "type": "json_invalid",
                        "loc": ["body"],
                        "msg": "Malformed JSON request body",
                    }
                ]
            },
        )

    if not isinstance(raw_body, dict):
        return JSONResponse(
            status_code=422,
            content={
                "detail": [
                    {
                        "type": "dict_type",
                        "loc": ["body"],
                        "msg": "Request body must be a JSON object",
                    }
                ]
            },
        )

    try:
        run_req = WorkflowRunRequest.model_validate(raw_body)
    except ValidationError as exc:
        return JSONResponse(
            status_code=422,
            content={"detail": _format_validation_errors(exc, prefix_loc=("body",))},
        )

    try:
        return run_workflow(workflow_id, run_req.task, run_req.params)
    except ValidationError as exc:
        return JSONResponse(
            status_code=422,
            content={"detail": _format_validation_errors(exc, prefix_loc=("body", "params"))},
        )


@app.post("/api/compare", response_model=CompareResponse)
def api_compare(payload: CompareRequest) -> CompareResponse:
    return evaluate_comparison(payload)
