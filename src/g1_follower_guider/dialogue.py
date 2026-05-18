"""Generate concise guide narration from a tour plan."""

from __future__ import annotations

from .schemas import TourPlan, TourStop


class GuideDialogue:
    """Turns planned stops into visitor-facing tour speech."""

    def render_plan(self, plan: TourPlan) -> str:
        """Render a complete tour plan as spoken-style text."""

        lines = [
            "Hello, I am the G1 Follower Guider.",
            plan.summary,
            "I will connect what we can physically see with the knowledge I learned during the walkthrough.",
            "",
        ]

        for index, stop in enumerate(plan.stops, start=1):
            lines.extend(self._render_stop(index, stop))

        lines.append("That completes this short autonomous guidance segment.")
        return "\n".join(lines)

    def _render_stop(self, index: int, stop: TourStop) -> list[str]:
        landmark = stop.landmark
        lines = [
            f"{index}. {landmark.name}",
            f"Location cue: {landmark.location_hint or 'learned route position'}.",
            landmark.description,
        ]

        if stop.evidence:
            evidence = stop.evidence[0]
            lines.append(f"Knowledge link {evidence.source_id}: {evidence.text}")

        if landmark.safety_notes:
            lines.append(f"Safety note: {' '.join(landmark.safety_notes)}")

        lines.append("")
        return lines
