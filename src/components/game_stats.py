"""A single whole-second game clock and quiet turn counts."""
import flet as ft
import theme
from game import clock
from state import StateContext


@ft.component
def Metric(label: str, value: str):
    return ft.Container(expand=True, padding=theme.Space.M,
        border_radius=theme.Radius.M, bgcolor=ft.Colors.SURFACE_CONTAINER,
        content=ft.Column(tight=True, spacing=theme.Space.XS,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[
                ft.Text(value, theme_style=theme.Text.HEADING,
                    color=ft.Colors.ON_SURFACE),
                ft.Text(label, theme_style=theme.Text.LABEL,
                    color=ft.Colors.ON_SURFACE_VARIANT, text_align=ft.TextAlign.CENTER),
            ]))


@ft.component
def GameStats():
    state = ft.use_context(StateContext)
    return ft.Column(tight=True, spacing=theme.Space.S,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH, controls=[
            ft.Row(spacing=theme.Space.S, controls=[
                Metric(state.t("total_time"), clock(state.total_seconds)),
                Metric(state.t("completed"), str(len(state.turns))),
            ]),
            ft.Text(state.t("paused") if state.phase == "paused" else
                f"{state.t('turn_number')} {len(state.turns) + 1}",
                color=ft.Colors.ON_SURFACE_VARIANT, theme_style=theme.Text.LABEL,
                text_align=ft.TextAlign.CENTER),
        ])
