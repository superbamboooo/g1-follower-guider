"""Shared data structures for scene learning and tour guidance."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Landmark:
    """A physical facility or route feature learned during a walkthrough."""

    id: str
    name: str
    aliases: tuple[str, ...] = ()
    description: str = ""
    location_hint: str = ""
    semantic_tags: tuple[str, ...] = ()
    knowledge_refs: tuple[str, ...] = ()
    safety_notes: tuple[str, ...] = ()


@dataclass(frozen=True)
class VisitorRequest:
    """A visitor's tour request after the robot has learned the scene."""

    utterance: str
    interests: tuple[str, ...] = ()
    time_budget_minutes: int = 5
    mobility_profile: str = "standard"


@dataclass(frozen=True)
class Evidence:
    """A retrieved knowledge snippet used to ground a tour statement."""

    source_id: str
    text: str
    score: float


@dataclass(frozen=True)
class TourStop:
    """One stop in an autonomous guided tour."""

    landmark: Landmark
    rationale: str
    evidence: tuple[Evidence, ...] = ()
    estimated_seconds: int = 60


@dataclass(frozen=True)
class TourPlan:
    """A complete tour sequence for a visitor request."""

    request: VisitorRequest
    stops: tuple[TourStop, ...] = field(default_factory=tuple)
    summary: str = ""
