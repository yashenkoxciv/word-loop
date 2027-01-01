"""Local game records and versioned preferences; no network required."""
import json
from dataclasses import asdict

import flet as ft
from fletbase import database

from models import GameRecord, Settings

PREFIX = "word_loop."
SCHEMA_VERSION = 1


class Storage:
    def __init__(self):
        self.prefs = ft.SharedPreferences()
        self.db = database.local("word_loop")
        self.games = self.db.collection("games", model=GameRecord)

    async def open(self):
        await self.db.open()
        version = await self.prefs.get(PREFIX + "version")
        if version != SCHEMA_VERSION:
            await self._migrate(version)

    async def _migrate(self, from_version):
        # Version one introduces the settings object; future upgrades go here.
        await self.prefs.set(PREFIX + "version", SCHEMA_VERSION)

    async def load_settings(self):
        raw = await self.prefs.get(PREFIX + "settings")
        return Settings(**json.loads(raw)) if raw else Settings()

    async def save_settings(self, settings: Settings):
        saved = await self.prefs.set(PREFIX + "settings", json.dumps(asdict(settings)))
        if not saved:
            raise OSError("Preferences write was not acknowledged")

    async def load_games(self):
        query = self.games.order_by("@created_at", database.Direction.DESC).limit(1000)
        batch = await query.get()
        snapshots = list(batch)
        while len(batch) == 1000:
            batch = await query.start_after(batch[-1]).get()
            snapshots.extend(batch)
        return [s.value for s in snapshots]

    def game_id(self):
        return self.games.doc().id

    async def save_game(self, game: GameRecord):
        await self.games.doc(game.id).set(game)
