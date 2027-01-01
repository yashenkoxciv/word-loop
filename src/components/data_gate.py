"""Shared localized loading and storage error states."""
import flet as ft
import theme
from state import StateContext


@ft.component
def DataGate():
    state = ft.use_context(StateContext)
    return ft.Container(
        expand=True, alignment=ft.Alignment.CENTER,
        content=ft.Column(tight=True, spacing=theme.Space.L,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[ft.ProgressRing(), ft.Text(state.t("loading"))]
            if state.status == "loading" else [
                ft.Text(state.t("load_error")),
                ft.FilledButton(state.t("retry"), on_click=state.load),
            ]),
    )
