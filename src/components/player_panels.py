"""The two large tap targets shared by setup and live play."""
import flet as ft
import theme
from components.screen import CompactContext
from state import StateContext


@ft.component
def PlayerPanel(player: int):
    state = ft.use_context(StateContext)
    active = state.active == player and state.in_game
    first = player == 0
    if state.in_game:
        fill = ft.Colors.PRIMARY_CONTAINER if active else ft.Colors.SURFACE_CONTAINER
        foreground = ft.Colors.ON_PRIMARY_CONTAINER if active else ft.Colors.ON_SURFACE
    else:
        fill = ft.Colors.PRIMARY_CONTAINER if first else ft.Colors.SECONDARY_CONTAINER
        foreground = ft.Colors.ON_PRIMARY_CONTAINER if first else ft.Colors.ON_SECONDARY_CONTAINER
    label = "tap_start" if state.phase == "setup" else (
        "paused" if state.phase == "paused" else "thinking" if active else "tap_turn")
    badge = (state.count("turns", state.player_turns(player)) if state.in_game
             else state.count("wins", state.wins(player)))
    return ft.FilledButton(
        key=f"player-{player}",
        height=theme.Size.LIVE_PLAYER_HEIGHT if state.in_game else theme.Size.PLAYER_HEIGHT,
        on_click=lambda: state.tap_player(player),
        disabled=state.phase == "paused" or state.saving,
        bgcolor=fill, color=foreground,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=theme.Radius.L),
            padding=theme.Space.S if state.in_game else theme.Space.L, elevation=0),
        content=ft.Column(tight=True, spacing=theme.Space.M if state.in_game else theme.Space.XS,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                    ft.Text(state.name(player), expand=True, max_lines=1,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            theme_style=theme.Text.HEADING if state.in_game else theme.Text.TITLE,
                            color=foreground),
                    ft.Text(badge,
                            theme_style=theme.Text.LABEL, color=foreground),
                ]),
                *([] if state.in_game else [
                    ft.Text(f"0{player + 1}", size=theme.Size.TIMER,
                        weight=ft.FontWeight.BOLD,
                        color=foreground, text_align=ft.TextAlign.CENTER)]),
                ft.Text(state.t(label), theme_style=theme.Text.LABEL,
                        color=foreground, text_align=ft.TextAlign.CENTER),
            ]),
    )


@ft.component
def PlayerPanels():
    compact = ft.use_context(CompactContext)
    state = ft.use_context(StateContext)
    if compact and state.in_game:
        return ft.Column(tight=True, spacing=theme.Space.M,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[PlayerPanel(0), PlayerPanel(1)])
    return ft.Row(spacing=theme.Space.L, controls=[
        ft.Container(expand=True, content=PlayerPanel(0)),
        ft.Container(expand=True, content=PlayerPanel(1)),
    ])
