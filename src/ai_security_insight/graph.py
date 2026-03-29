"""LangGraph: Planning → Search → Analyze → Notify."""

from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from ai_security_insight.nodes.analyze import analyze_node
from ai_security_insight.nodes.notify import notify_node
from ai_security_insight.nodes.planning import planning_node
from ai_security_insight.nodes.search import search_node
from ai_security_insight.state import AgentState


def build_graph():
    """Compile the AI-Security Insight workflow."""
    graph = StateGraph(AgentState)
    graph.add_node("planning", planning_node)
    graph.add_node("search", search_node)
    graph.add_node("analyze", analyze_node)
    graph.add_node("notify", notify_node)

    graph.add_edge(START, "planning")
    graph.add_edge("planning", "search")
    graph.add_edge("search", "analyze")
    graph.add_edge("analyze", "notify")
    graph.add_edge("notify", END)

    return graph.compile()
