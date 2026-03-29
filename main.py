#!/usr/bin/env python3
"""
AI-Security Insight Agent — entrypoint.

환경:
  cd ai_security_insight && python -m venv .venv && source .venv/bin/activate
  pip install -e .

실행:
  python main.py

매일 10시 브리핑: 이 스크립트를 APScheduler/cron/systemd timer로 감싸고,
notify 단계에서 Slack/Discord 웹훅으로 `notification_body`를 전송하면 됨.
"""

from __future__ import annotations

from ai_security_insight.graph import build_graph


def main() -> None:
    graph = build_graph()
    initial = {
        "user_goal": "Connect practitioner LLM/agent pain (forums) with latest AI-related CVEs and advisories.",
        "run_id": "local-1",
        "iteration": 0,
    }
    result = graph.invoke(initial)

    print("--- status ---")
    print(result.get("status"))
    print("\n--- briefing (preview) ---")
    print(result.get("notification_body", ""))


if __name__ == "__main__":
    main()
