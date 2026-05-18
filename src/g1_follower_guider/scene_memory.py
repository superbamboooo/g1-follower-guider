"""Scene memory for landmarks learned from a guided walkthrough."""

from __future__ import annotations

import json
from pathlib import Path

from .knowledge_base import tokenize
from .schemas import Landmark


class SceneMemory:
    """Stores grounded landmarks and retrieves them for visitor requests."""

    def __init__(self, site_name: str, landmarks: list[Landmark] | None = None):
        self.site_name = site_name
        self.landmarks = landmarks or []

    @classmethod
    def from_json(cls, path: str | Path) -> "SceneMemory":
        """Load scene memory from a JSON file."""

        data = json.loads(Path(path).read_text(encoding="utf-8"))
        landmarks = [
            Landmark(
                id=item["id"],
                name=item["name"],
                aliases=tuple(item.get("aliases", [])),
                description=item.get("description", ""),
                location_hint=item.get("location_hint", ""),
                semantic_tags=tuple(item.get("semantic_tags", [])),
                knowledge_refs=tuple(item.get("knowledge_refs", [])),
                safety_notes=tuple(item.get("safety_notes", [])),
            )
            for item in data.get("landmarks", [])
        ]
        return cls(data.get("site_name", "Unnamed site"), landmarks)

    def add_landmark(self, landmark: Landmark) -> None:
        """Add or replace a landmark by stable id."""

        self.landmarks = [item for item in self.landmarks if item.id != landmark.id]
        self.landmarks.append(landmark)

    def find_landmarks(self, query: str, top_k: int = 4) -> tuple[Landmark, ...]:
        """Find landmarks relevant to a visitor query."""

        query_tokens = tokenize(query)
        ranked: list[tuple[int, Landmark]] = []
        for landmark in self.landmarks:
            text = " ".join(
                [
                    landmark.name,
                    *landmark.aliases,
                    landmark.description,
                    landmark.location_hint,
                    *landmark.semantic_tags,
                ]
            )
            overlap = len(query_tokens & tokenize(text))
            if overlap > 0:
                ranked.append((overlap, landmark))

        if not ranked:
            return tuple(self.landmarks[:top_k])

        ranked.sort(key=lambda item: (-item[0], item[1].name))
        return tuple(landmark for _, landmark in ranked[:top_k])

    def to_dict(self) -> dict[str, object]:
        """Serialize scene memory to a JSON-compatible dictionary."""

        return {
            "site_name": self.site_name,
            "landmarks": [
                {
                    "id": landmark.id,
                    "name": landmark.name,
                    "aliases": list(landmark.aliases),
                    "description": landmark.description,
                    "location_hint": landmark.location_hint,
                    "semantic_tags": list(landmark.semantic_tags),
                    "knowledge_refs": list(landmark.knowledge_refs),
                    "safety_notes": list(landmark.safety_notes),
                }
                for landmark in self.landmarks
            ],
        }
