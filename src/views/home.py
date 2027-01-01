"""Game tab: choose a noun, tap to play, and close the loop."""
import flet as ft
import theme
from components.data_gate import DataGate
from components.game_actions import GameActions
from components.game_stats import GameStats
from components.player_panels import PlayerPanels
from components.result import Result
from components.screen import Screen
from components.setup import Rules, Setup
from components.word_card import WordCard
from state import StateContext


@ft.component
def HomeScreen():
    state = ft.use_context(StateContext)
    if state.status != "ready":
        return Screen("Word Loop", DataGate(), tab="/")
    controls = [
        ft.Container(height=theme.Space.XS),
        *([] if state.in_game else [
            ft.Text(state.t("tagline"), theme_style=theme.Text.TITLE,
                text_align=ft.TextAlign.CENTER, color=ft.Colors.ON_SURFACE_VARIANT)]),
        WordCard(),
    ]
    if state.phase == "finished":
        controls.append(Result())
    elif state.phase == "setup":
        controls.extend([Setup(), PlayerPanels(), Rules()])
    else:
        controls.extend([GameStats(), PlayerPanels(), GameActions()])
    controls.append(ft.Container(height=theme.Space.L))
    return Screen("Word Loop", tab="/", body=ft.ListView(
        expand=True, spacing=theme.Space.M, controls=controls))
