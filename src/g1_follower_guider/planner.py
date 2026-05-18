"""Visitor-aware tour planning over learned scene memory."""

from __future__ import annotations

from .knowledge_base import KnowledgeBase
from .scene_memory import SceneMemory
from .schemas import TourPlan, TourStop, VisitorRequest


class TourPlanner:
    """Selects tour stops and supporting evidence for a visitor request."""

    def __init__(self, scene_memory: SceneMemory, knowledge_base: KnowledgeBase):
        self.scene_memory = scene_memory
        self.knowledge_base = knowledge_base

    def plan(self, request: VisitorRequest) -> TourPlan:
        """Create an ordered tour plan from the visitor request."""

        query = " ".join([request.utterance, *request.interests])
        candidates = self.scene_memory.find_landmarks(query)
        max_stops = max(1, min(len(candidates), request.time_budget_minutes // 2 + 1))

        stops: list[TourStop] = []
        for landmark in candidates[:max_stops]:
            evidence = self.knowledge_base.search(
                f"{query} {landmark.name} {' '.join(landmark.semantic_tags)}",
                top_k=2,
                preferred_ids=landmark.knowledge_refs,
            )
            rationale = (
                f"Relevant to '{request.utterance}' because it connects the physical "
                f"site marker '{landmark.name}' with {', '.join(landmark.semantic_tags) or 'site context'}."
            )
            stops.append(
                TourStop(
                    landmark=landmark,
                    rationale=rationale,
                    evidence=evidence,
                    estimated_seconds=75 if evidence else 45,
                )
            )

        summary = (
            f"Planned {len(stops)} stop(s) for {self.scene_memory.site_name} "
            f"within approximately {request.time_budget_minutes} minute(s)."
        )
        return TourPlan(request=request, stops=tuple(stops), summary=summary)
