"""Analyze node: fuse security intel + practitioner discourse into a briefing."""

from __future__ import annotations

from ai_security_insight.state import AgentState


def analyze_node(state: AgentState) -> dict:
    """Combine raw signals; later: LLM summarization + citation grounding."""
    sec = state.get("security_signals") or []
    com = state.get("community_signals") or []

    takeaways = [
        f"Collected {len(sec)} security-oriented items (CVE/advisory/blog stubs).",
        f"Collected {len(com)} community-oriented items (Reddit/SO stubs).",
        "Next: add retrieval + LLM to map CVE themes to recurring deployment complaints.",
    ]

    md = (
        "## AI–Security Insight (draft)\n\n"
        "### Industry / practitioner signals\n"
        "- (stub) Align Stack Overflow / r/MachineLearning threads with guardrail pain.\n\n"
        "### Security / research signals\n"
        "- (stub) Tie NVD keywords to affected ML stacks and mitigations.\n\n"
        "### Bridge\n"
        "- Highlight overlaps: e.g. injection class issues in APIs vs. academic threat models.\n"
    )

    return {
        "synthesis_markdown": md,
        "key_takeaways": takeaways,
        "open_questions": [
            "Which CVE families matter most to your org's LLM stack?",
            "Do community reports mention agent tool-use boundaries?",
        ],
        "status": "partial" if state.get("errors") else "ok",
    }
