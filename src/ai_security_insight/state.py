"""Shared graph state: security intel, community discourse, analysis, notify payload."""

from __future__ import annotations

from operator import add
from typing import Annotated, Any, Literal, TypedDict


class SearchPlan(TypedDict, total=False):
    """Output of the planning node: what to fetch and from where."""

    security_queries: list[str]
    """e.g. NVD/CVE keyword searches, vendor advisory RSS terms."""

    community_queries: list[str]
    """e.g. subreddit + StackOverflow tagged searches."""

    sources_security: list[Literal["cve_nvd", "advisory_rss", "tech_blog_rss"]]
    sources_community: list[Literal["reddit", "stackoverflow", "discord_export"]]


class RawSignal(TypedDict, total=False):
    """One fetched item before analysis (normalized shape)."""

    source: str
    kind: Literal["cve", "advisory", "blog", "reddit", "stackoverflow", "other"]
    title: str
    url: str
    snippet: str
    metadata: dict[str, Any]


class AgentState(TypedDict, total=False):
    """LangGraph state for the AI-Security Insight Agent."""

    # --- input / control ---
    user_goal: str
    """High-level objective for this run (e.g. daily briefing theme)."""

    run_id: str
    iteration: int

    # --- planning ---
    plan: SearchPlan
    planning_notes: str

    # --- search (append-only raw corpus) ---
    security_signals: Annotated[list[RawSignal], add]
    community_signals: Annotated[list[RawSignal], add]

    # --- analyze ---
    synthesis_markdown: str
    """Bridges industry pain ↔ academic/security framing."""

    key_takeaways: list[str]
    open_questions: list[str]

    # --- notify (10:00 messenger hook later) ---
    notification_title: str
    notification_body: str
    notification_channels: list[str]
    """e.g. slack, discord_webhook — wired in a later stage."""

    # --- ops ---
    errors: Annotated[list[str], add]
    status: Literal["ok", "partial", "failed"]
