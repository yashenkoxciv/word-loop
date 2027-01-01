"""The shared starting-word anchor, always visible."""
import flet as ft
import theme
from state import StateContext


@ft.component
def WordCard():
    state = ft.use_context(StateContext)
    return ft.Container(
        padding=theme.Space.M if state.in_game else theme.Space.XL,
        border_radius=theme.Radius.L,
        bgcolor=ft.Colors.PRIMARY_CONTAINER,
        content=ft.Column(tight=True, spacing=theme.Space.XS,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(state.t("start_word"), theme_style=theme.Text.LABEL,
                        color=ft.Colors.ON_PRIMARY_CONTAINER),
                ft.Text(state.word, theme_style=theme.Text.HEADING if state.in_game else theme.Text.HERO,
                        weight=ft.FontWeight.BOLD, text_align=ft.TextAlign.CENTER,
                        color=ft.Colors.ON_PRIMARY_CONTAINER),
                *([] if state.in_game else [
                    ft.Text(state.t(state.category), theme_style=theme.Text.LABEL,
                        color=ft.Colors.ON_PRIMARY_CONTAINER)]),
            ]),
    )
