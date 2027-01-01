"""Completed games and lifetime scores for the two player profiles."""
from datetime import datetime
import flet as ft
import theme
from components.data_gate import DataGate
from components.game_stats import Metric
from components.screen import Screen
from game import clock
from state import StateContext


@ft.component
def GameRow(game):
    state = ft.use_context(StateContext)
    page = ft.context.page
    name = game.name1 if game.winner == 0 else game.name2
    dt = datetime.fromisoformat(game.played_at).astimezone()
    date = dt.strftime("%d.%m.%Y · %H:%M" if state.settings.language in ("ru", "kk") else "%Y-%m-%d · %H:%M")
    return ft.Container(border_radius=theme.Radius.M, bgcolor=ft.Colors.SURFACE_CONTAINER,
        padding=theme.Space.S,
        content=ft.ListTile(key=f"game-{game.id}",
            title=ft.Text(game.word, theme_style=theme.Text.TITLE),
            subtitle=ft.Text(
                f"{name} · {state.t('winner')}\n{date}\n{state.count('turns', len(game.turns))} · {clock(game.duration)}"),
            is_three_line=True,
            leading=ft.Icon(ft.Icons.EMOJI_EVENTS, color=ft.Colors.PRIMARY),
            on_click=lambda: page.navigate(f"/history/{game.id}")))


@ft.component
def Scoreboard():
    state = ft.use_context(StateContext)
    return ft.Column(tight=True, spacing=theme.Space.M, controls=[
        ft.Text(state.t("scoreboard"), theme_style=theme.Text.HEADING),
        ft.Row(spacing=theme.Space.M, controls=[
            Metric(state.name(0), f"{state.wins(0)}"),
            Metric(state.name(1), f"{state.wins(1)}"),
        ]),
        ft.Text(state.count("finished_games", len(state.games)),

            color=ft.Colors.ON_SURFACE_VARIANT),
    ])


@ft.component
def HistoryScreen():
    state = ft.use_context(StateContext)
    if state.status != "ready":
        return Screen(state.t("history"), DataGate(), tab="/history")
    controls = [ft.Container(height=theme.Space.S), Scoreboard()]
    if not state.durable:
        controls.append(ft.Text(state.t("storage_warning"), color=ft.Colors.ERROR))
    if not state.games:
        controls.append(ft.Container(padding=theme.Space.XL,
            content=ft.Column(tight=True, spacing=theme.Space.M,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[
                    ft.Icon(ft.Icons.LOOP, size=theme.Size.LOGO, color=ft.Colors.PRIMARY),
                    ft.Text(state.t("no_games"), theme_style=theme.Text.TITLE,
                        text_align=ft.TextAlign.CENTER),
                    ft.Text(state.t("no_games_hint"), text_align=ft.TextAlign.CENTER,
                        color=ft.Colors.ON_SURFACE_VARIANT),
                ])))
    controls.extend(GameRow(game, key=game.id) for game in state.games)
    controls.append(ft.Container(height=theme.Space.L))
    return Screen(state.t("history"), tab="/history",
        body=ft.ListView(expand=True, spacing=theme.Space.L, controls=controls))
