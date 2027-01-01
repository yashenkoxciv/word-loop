"""Saved result and rematch action."""
import flet as ft
import theme
from components.game_stats import Metric
from game import clock
from state import StateContext


@ft.component
def Result():
    state = ft.use_context(StateContext)
    page = ft.context.page
    game = state.result
    name = game.name1 if game.winner == 0 else game.name2
    return ft.Column(tight=True, spacing=theme.Space.L,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH, controls=[
            ft.Icon(ft.Icons.EMOJI_EVENTS, size=theme.Size.LOGO, color=ft.Colors.PRIMARY),
            ft.Text(f"{name} {state.t('won')}", theme_style=theme.Text.HEADING,
                text_align=ft.TextAlign.CENTER),
            ft.Text(state.t("saved_result"), text_align=ft.TextAlign.CENTER,
                color=ft.Colors.ON_SURFACE_VARIANT),
            ft.Row(spacing=theme.Space.S, controls=[
                Metric(state.t("total_time"), clock(game.duration)),
                Metric(state.t("completed"), str(len(game.turns))),
            ]),
            ft.FilledButton(state.t("rematch"), height=theme.Size.ACTION,
                on_click=state.new_game),
            ft.TextButton(state.t("details"),
                on_click=lambda: page.navigate(f"/history/{game.id}")),
        ])
