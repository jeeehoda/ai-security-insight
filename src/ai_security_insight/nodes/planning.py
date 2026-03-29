"""Planning node: turn user_goal into concrete search dimensions."""

from __future__ import annotations

from ai_security_insight.state import AgentState, SearchPlan


def planning_node(state: AgentState) -> dict:
    """Derive CVE/advisory/blog queries and community scrape queries."""
    goal = (state.get("user_goal") or "").strip() or "Daily AI security + engineering pain briefing"
    iteration = int(state.get("iteration") or 0)

    plan: SearchPlan = {
        "security_queries": [
            f"{goal} machine learning CVE",
            "LLM inference security advisory",
            "agentic AI vulnerability",
        ],
        "community_queries": [
            "LLM deployment production",
            "agent control guardrails",
            "prompt injection mitigation",
        ],
        "sources_security": ["cve_nvd", "advisory_rss", "tech_blog_rss"],
        "sources_community": ["reddit", "stackoverflow"],
    }

    return {
        "plan": plan,
        "planning_notes": "Stub planner: replace with LLM planner + curated source registry.",
        "iteration": iteration + 1,
    }
