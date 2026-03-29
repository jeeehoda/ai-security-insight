"""Search node: fetch CVE/advisory/blog + community threads (stubs for now)."""

from __future__ import annotations

from ai_security_insight.state import AgentState, RawSignal


def _stub_security(plan: dict) -> list[RawSignal]:
    queries = plan.get("security_queries") or ["AI security"]
    out: list[RawSignal] = []
    for q in queries[:3]:
        out.append(
            {
                "source": "stub_nvd",
                "kind": "cve",
                "title": f"[stub] CVE-related hit: {q[:40]}…",
                "url": "https://nvd.nist.gov/",
                "snippet": "Wire NVD API / vendor RSS here.",
                "metadata": {"query": q},
            }
        )
    return out


def _stub_community(plan: dict) -> list[RawSignal]:
    queries = plan.get("community_queries") or ["LLM"]
    out: list[RawSignal] = []
    for q in queries[:3]:
        out.append(
            {
                "source": "stub_reddit_stackoverflow",
                "kind": "reddit",
                "title": f"[stub] Community: {q[:50]}…",
                "url": "https://stackoverflow.com/questions/tagged/llm",
                "snippet": "Wire Reddit API, Stack Exchange API, or Discord export here.",
                "metadata": {"query": q},
            }
        )
    return out


def search_node(state: AgentState) -> dict:
    """Populate security_signals and community_signals (replace with real tools)."""
    plan = state.get("plan") or {}
    errors: list[str] = []
    if not plan:
        errors.append("search: empty plan")

    return {
        "security_signals": _stub_security(plan),
        "community_signals": _stub_community(plan),
        "errors": errors,
    }
