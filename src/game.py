"""Pure timing, pace and form rules."""
from models import PlayerDraft


def clock(seconds: float, tenths: bool = False) -> str:
    seconds = max(0, seconds)
    whole = int(seconds)
    minutes, secs = divmod(whole, 60)
    hours, minutes = divmod(minutes, 60)
    base = f"{hours:d}:{minutes:02d}:{secs:02d}" if hours else f"{minutes:02d}:{secs:02d}"
    return f"{base}.{int(seconds * 10) % 10}" if tenths else base


def pace(seconds: float) -> str:
    if seconds < 5:
        return "fast"
    if seconds < 12:
        return "steady"
    return "slow"


def validate_players(draft: PlayerDraft) -> dict[str, str]:
    errors = {}
    for field in ("name1", "name2"):
        if len(getattr(draft, field).strip()) > 24:
            errors[field] = "name_length"
    if draft.name1.strip() and draft.name1.strip().casefold() == draft.name2.strip().casefold():
        errors["name2"] = "different_names"
    return errors


def valid_word(word: str) -> bool:
    return bool(word.strip()) and len(word.strip()) <= 40
