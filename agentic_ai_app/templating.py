"""Zero-dependency HTML template renderer using Python stdlib only."""

from __future__ import annotations

import html
from pathlib import Path
from string import Template
from typing import Any

from fastapi.responses import HTMLResponse

TEMPLATES_DIR = (Path(__file__).resolve().parent / "templates").resolve()


def _resolve_template_path(template_name: str) -> Path:
    if not template_name or Path(template_name).is_absolute():
        raise ValueError(f"Invalid template path: {template_name!r}")
    if ".." in Path(template_name).parts:
        raise ValueError(f"Path traversal not allowed in template name: {template_name!r}")
    candidate = (TEMPLATES_DIR / template_name).resolve()
    try:
        candidate.relative_to(TEMPLATES_DIR)
    except ValueError as exc:
        raise ValueError(f"Template escapes templates directory: {template_name!r}") from exc
    if not candidate.is_file():
        raise FileNotFoundError(f"Template not found: {template_name!r}")
    return candidate


def render_template_str(
    template_name: str,
    context: dict[str, Any],
    raw_html_keys: set[str] | None = None,
) -> str:
    """Render an HTML template to a string, HTML-escaping all values by default."""
    raw_keys = raw_html_keys or set()
    template_path = _resolve_template_path(template_name)
    raw_template = template_path.read_text(encoding="utf-8")

    rendered_context: dict[str, str] = {}
    for key, value in context.items():
        text_val = "" if value is None else str(value)
        if key in raw_keys:
            rendered_context[key] = text_val
        else:
            rendered_context[key] = html.escape(text_val, quote=True)

    return Template(raw_template).substitute(rendered_context)


def render_template(
    template_name: str,
    context: dict[str, Any],
    raw_html_keys: set[str] | None = None,
    status_code: int = 200,
) -> HTMLResponse:
    """Render an HTML template directly to an HTMLResponse."""
    body = render_template_str(template_name, context, raw_html_keys=raw_html_keys)
    return HTMLResponse(content=body, status_code=status_code)


def render_page(
    template_name: str,
    page_context: dict[str, Any],
    *,
    title: str,
    active_path: str,
    nav_links: list[tuple[str, str]],
    raw_html_keys: set[str] | None = None,
    status_code: int = 200,
) -> HTMLResponse:
    """Render an inner page template and wrap it inside base.html."""
    inner_html = render_template_str(template_name, page_context, raw_html_keys=raw_html_keys)

    nav_items: list[str] = []
    for href, label in nav_links:
        is_active = href == active_path
        cls = "nav-link is-active" if is_active else "nav-link"
        aria_current = ' aria-current="page"' if is_active else ""
        nav_items.append(
            f'<a class="{cls}" href="{html.escape(href, quote=True)}"{aria_current}>'
            f"{html.escape(label, quote=True)}</a>"
        )
    nav_links_html = "\n          ".join(nav_items)

    base_context = {
        "page_title": f"{title} · Agentic AI Studio",
        "brand_title": "Agentic AI Studio",
        "brand_badge": "Port 8002 · Multi-Agent System",
        "sibling_url": "http://127.0.0.1:8001",
        "sibling_label": "Compare: AI Agents Studio (8001)",
        "nav_links_html": nav_links_html,
        "content_html": inner_html,
    }
    return render_template(
        "base.html",
        base_context,
        raw_html_keys={"nav_links_html", "content_html"},
        status_code=status_code,
    )
