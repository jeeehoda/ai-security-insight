"""Notify node: shape payload for messenger (Slack/Discord/Telegram) + future 10:00 schedule."""

from __future__ import annotations

from ai_security_insight.state import AgentState


def notify_node(state: AgentState) -> dict:
    """Build title/body for daily briefing; scheduler hooks in a later stage."""
    title = "AI–Security Insight — daily briefing"
    body_parts = [
        state.get("notification_title") or title,
        "",
        state.get("synthesis_markdown") or "",
        "",
        "### Key takeaways",
    ]
    for t in state.get("key_takeaways") or []:
        body_parts.append(f"- {t}")
    body = "\n".join(body_parts)

    # Placeholder: APScheduler cron "0 10 * * *" or host cron → invoke graph → webhook
    channels = list(state.get("notification_channels") or ["stdout"])

    return {
        "notification_title": title,
        "notification_body": body,
        "notification_channels": channels,
    }
