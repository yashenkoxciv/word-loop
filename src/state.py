"""Shared game state. All writes and timing transitions live here."""
import asyncio
import logging
import random
import time
from dataclasses import replace
from datetime import datetime, timezone

import flet as ft

from data import WORDS
from game import valid_word, validate_players
from i18n import quantity, tr
from models import GameRecord, PlayerDraft, Settings, Turn

log = logging.getLogger(f"app.{__name__}")


@ft.observable
class AppState:
    def __init__(self, storage):
        self._storage = storage
        self._settings_lock = asyncio.Lock()
        self._mark = 0.0
        self.status = "loading"
        self.settings = Settings()
        self.games: list[GameRecord] = []
        self.durable = True
        self.phase = "setup"
        self.category = "easy"
        self.word = "Cat"
        self.game_language = "en"
        self.active = None
        self.turns: list[Turn] = []
        self.carried = 0.0
        self.now = time.monotonic()
        self.result = None
        self.saving = False

    def t(self, key):
        return tr(self.settings.language, key)

    def count(self, key, number):
        return quantity(self.settings.language, key, number)

    def name(self, player):
        return (self.settings.name1 if player == 0 else self.settings.name2) or self.t(f"player{player + 1}")

    @property
    def in_game(self):
        return self.phase in ("playing", "paused")

    @property
    def current_seconds(self):
        return self.carried + (max(0.0, self.now - self._mark) if self.phase == "playing" else 0.0)

    @property
    def total_seconds(self):
        return sum(t.seconds for t in self.turns) + self.current_seconds

    def player_turns(self, player):
        return sum(t.player == player for t in self.turns)

    def player_seconds(self, player):
        return sum(t.seconds for t in self.turns if t.player == player) + (self.current_seconds if self.active == player else 0)

    def wins(self, player):
        return sum(g.winner == player for g in self.games)

    async def load(self):
        self.status = "loading"
        try:
            await self._storage.open()
            self.settings = await self._storage.load_settings()
            self.games = await self._storage.load_games()
            self.durable = self._storage.db.durable
            self.suggest()
            self.status = "ready"
        except Exception:
            log.exception("Could not open local game data")
            self.status = "error"

    async def update_settings(self, **changes):
        async with self._settings_lock:
            settings = replace(self.settings, **changes)
            if settings.language not in ("en", "ru", "kk") or settings.theme not in ("system", "light", "dark"):
                raise ValueError("Invalid preference")
            if "name1" in changes or "name2" in changes:
                if self.in_game or validate_players(PlayerDraft(settings.name1, settings.name2)):
                    return
            await self._storage.save_settings(settings)
            language_changed = settings.language != self.settings.language
            self.settings = settings
            if language_changed and self.phase == "setup":
                self.suggest()

    def suggest(self, category=None):
        if self.phase != "setup":
            return
        if category is not None:
            self.category = category
        if self.category not in WORDS[self.settings.language]:
            self.category = "easy"
        words = WORDS[self.settings.language][self.category]
        self.word = random.choice([w for w in words if w != self.word])
        self.game_language = self.settings.language

    def custom_word(self, word):
        if self.phase == "setup" and valid_word(word):
            self.word = word.strip()
            self.category = "custom"
            self.game_language = self.settings.language

    def tap_player(self, player):
        if self.saving or self.phase in ("paused", "finished") or self.active == player:
            return
        now = time.monotonic()
        if self.phase == "playing":
            self.turns = [*self.turns, Turn(self.active, self.carried + now - self._mark)]
        else:
            self.turns = []
        self.active = player
        self.carried = 0.0
        self._mark = now
        self.now = now
        self.phase = "playing"
        log.debug("Turn %s started for player %s", len(self.turns) + 1, player)

    def tick(self):
        if self.phase == "playing":
            self.now = time.monotonic()

    def pause(self):
        if self.phase == "playing":
            self.carried += time.monotonic() - self._mark
            self.phase = "paused"

    def resume(self):
        if self.phase == "paused" and not self.saving:
            self._mark = time.monotonic()
            self.now = self._mark
            self.phase = "playing"

    async def finish(self):
        if self.saving or not self.in_game or self.active not in (0, 1):
            return
        self.pause()
        self.saving = True
        try:
            turns = [*self.turns, Turn(self.active, self.carried)]
            game = GameRecord(
                id=self._storage.game_id(), word=self.word, category=self.category,
                language=self.game_language, name1=self.name(0), name2=self.name(1),
                winner=self.active, duration=sum(t.seconds for t in turns),
                played_at=datetime.now(timezone.utc).isoformat(), turns=turns,
            )
            await self._storage.save_game(game)
            self.games = [game, *self.games]
            self.turns = turns
            self.carried = 0.0
            self.result = game
            self.phase = "finished"
        finally:
            self.saving = False

    def new_game(self):
        if self.saving:
            return
        self.phase = "setup"
        self.active = None
        self.turns = []
        self.carried = 0.0
        self.result = None
        self.suggest()


StateContext = ft.create_context(None)
