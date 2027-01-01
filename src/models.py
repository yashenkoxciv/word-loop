"""Immutable settings, drafts and game records."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    language: str = "en"
    name1: str = ""
    name2: str = ""
    theme: str = "system"


@dataclass(frozen=True)
class PlayerDraft:
    name1: str = ""
    name2: str = ""


@dataclass(frozen=True)
class WordDraft:
    word: str = ""


@dataclass(frozen=True)
class Turn:
    player: int
    seconds: float


@dataclass(frozen=True)
class GameRecord:
    id: str
    word: str
    category: str
    language: str
    name1: str
    name2: str
    winner: int
    duration: float
    played_at: str
    turns: list[Turn] = field(default_factory=list)
