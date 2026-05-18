"""Command-line demo for the G1 Follower Guider reference stack."""

from __future__ import annotations

import argparse

from .dialogue import GuideDialogue
from .knowledge_base import KnowledgeBase
from .planner import TourPlanner
from .scene_memory import SceneMemory
from .schemas import VisitorRequest


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a G1 Follower Guider tour demo.")
    parser.add_argument("--scene", required=True, help="Path to learned scene_map.json.")
    parser.add_argument("--knowledge", required=True, help="Path to site_knowledge.md.")
    parser.add_argument("--request", required=True, help="Visitor request to guide against.")
    parser.add_argument("--minutes", type=int, default=5, help="Tour time budget in minutes.")
    parser.add_argument(
        "--interest",
        action="append",
        default=[],
        help="Optional visitor interest. Repeat this flag for multiple interests.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    scene_memory = SceneMemory.from_json(args.scene)
    knowledge_base = KnowledgeBase.from_markdown(args.knowledge)
    planner = TourPlanner(scene_memory, knowledge_base)
    request = VisitorRequest(
        utterance=args.request,
        interests=tuple(args.interest),
        time_budget_minutes=args.minutes,
    )
    plan = planner.plan(request)
    print(GuideDialogue().render_plan(plan))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
