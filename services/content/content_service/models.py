"""Pydantic models mirroring the content JSON format exactly (unknown fields are rejected)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


Kind = Literal["mcq", "one_word", "structured", "diagram"]
Medium = Literal["en", "si", "ta"]


class Question(Strict):
    id: str
    kind: Kind
    topic: str | None = None
    difficulty: int = Field(ge=1, le=3)
    stem: str
    options: list[str] | None = None
    image: str | None = None
    image_caption: str | None = None
    section_title: str | None = None


class Equation(Strict):
    lhs: str
    rhs: str | None = None
    trail: str | None = None
    num: str | None = None
    den: str | None = None


class NoteImage(Strict):
    path: str
    caption: str | None = None


class NoteSection(Strict):
    heading: str
    points: list[str] = []
    equations: list[Equation] = []
    images: list[NoteImage] = []


class Notes(Strict):
    intro: str
    sections: list[NoteSection]


class Activity(Strict):
    title: str
    aim: str
    materials: list[str]
    steps: list[str]
    observation: str | None = None
    conclusion: str | None = None
    setup_image: str | None = None


class Worked(Strict):
    problem: str
    steps: list[str]
    answer: str


class Practice(Strict):
    problem: str
    answer: str


class PracticalSection(Strict):
    heading: str
    method: list[str] = []
    worked: list[Worked] = []
    practice: list[Practice] = []


class Practical(Strict):
    intro: str
    sections: list[PracticalSection]


class Chapter(Strict):
    id: str
    curriculum: str
    subject: str
    grade: str
    part: str | None = None
    number: int = Field(ge=1)
    title: str
    strands: str | None = None
    medium: Medium = "en"
    syllabus_version: str
    summary: str | None = None
    questions: list[Question]
    notes: Notes | None = None
    activities: list[Activity] = []
    practical: Practical | None = None


class AnswerKey(Strict):
    correct_index: int | None = None
    correct_text: str | None = None
    explanation: str | None = None


class ChapterFile(Strict):
    chapter: Chapter
    answer_keys: dict[str, AnswerKey]


class ManifestCounts(Strict):
    mcq: int
    one_word: int
    structured: int
    diagram: int
    activities: int
    notes_sections: int
    practical_sections: int


class ManifestEntry(Strict):
    id: str
    subject: str
    grade: str
    part: str | None = None
    number: int
    title: str
    file: str
    counts: ManifestCounts


class Manifest(Strict):
    curriculum: str
    medium: Medium
    chapters: list[ManifestEntry]
