"""A completed game's per-turn timing breakdown."""
import flet as ft
import theme
from components.data_gate import DataGate
from components.game_stats import Metric
from components.screen import Screen
from game import clock
from i18n import LANGUAGES
from state import StateContext


@ft.component
def DetailsScreen():
    state = ft.use_context(StateContext)
    game_id = ft.use_route_params().get("id")
    game = next((g for g in state.games if g.id == game_id), None)
    if state.status != "ready":
        return Screen(state.t("details"), DataGate())
    if not game:
        return Screen(state.t("details"), ft.Text(state.t("not_found")))
    winner = game.name1 if game.winner == 0 else game.name2
    controls = [
        ft.Container(height=theme.Space.S),
        ft.Text(game.word, theme_style=theme.Text.HERO, text_align=ft.TextAlign.CENTER),
        ft.Text(f"{state.t('winner')}: {winner}", theme_style=theme.Text.TITLE,
            text_align=ft.TextAlign.CENTER),
        ft.Text(f"{game.name1} · {game.name2} · {state.t(game.category)} · " +
            LANGUAGES.get(game.language, "English"),
            color=ft.Colors.ON_SURFACE_VARIANT, text_align=ft.TextAlign.CENTER),
        ft.Row(spacing=theme.Space.S, controls=[
            Metric(state.t("total_time"), clock(game.duration)),
            Metric(state.t("completed"), str(len(game.turns))),
        ]),
        ft.Text(f"{state.t('average')}: {clock(game.duration / max(1, len(game.turns)), True)}",
            color=ft.Colors.ON_SURFACE_VARIANT),
        ft.Text(state.t("last_turns"), theme_style=theme.Text.TITLE),
    ]
    for index, turn in enumerate(game.turns):
        controls.append(ft.ListTile(key=f"turn-{index}",
            leading=ft.Text(str(index + 1), theme_style=theme.Text.TITLE),
            title=ft.Text(game.name1 if turn.player == 0 else game.name2),
            trailing=ft.Text(clock(turn.seconds, True)),
            bgcolor=ft.Colors.SURFACE_CONTAINER if index % 2 == 0 else None))
    controls.append(ft.Container(height=theme.Space.L))
    return Screen(state.t("details"), ft.ListView(expand=True,
        spacing=theme.Space.M, controls=controls))
