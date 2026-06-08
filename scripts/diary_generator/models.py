from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date


@dataclass(frozen=True)
class ProjectPhase:
    name: str
    week_start: int
    week_end: int
    goals: list[str]


@dataclass(frozen=True)
class ProjectConfig:
    project_name: str
    start_date: date
    end_date: date
    output_directories: dict[str, str]
    technology_stack: list[str]
    phases: list[ProjectPhase]


@dataclass(frozen=True)
class WeekBlueprint:
    focus: str
    modules: list[str]
    achievements: list[str]
    challenge: str
    resolution: str
    learning: str
    technologies: list[str]


@dataclass(frozen=True)
class DailyEntry:
    entry_date: date
    week_number: int
    phase: str
    focus: str
    tasks: list[str]
    technologies: list[str]
    issue: str
    solution: str
    learning: str
    time_spent_hours: float


@dataclass(frozen=True)
class WeeklySummary:
    week_number: int
    start_date: date
    end_date: date
    phase: str
    focus: str
    overview: str
    features_completed: list[str]
    bugs_fixed: list[str]
    technical_challenges: list[str]
    learnings: list[str]
    technologies: list[str]
    achievements: list[str]
    daily_entries: list[DailyEntry] = field(default_factory=list)
