"""Autosaved player-name drafts; scores belong to stable player slots."""
from dataclasses import replace
import flet as ft
import theme
from components.feedback import run_action
from game import validate_players
from models import PlayerDraft
from state import StateContext


@ft.component
def PlayerNames():
    state = ft.use_context(StateContext)
    draft, set_draft = ft.use_state(lambda: PlayerDraft(state.settings.name1, state.settings.name2))
    submitted, set_submitted = ft.use_state(False)
    saving, set_saving = ft.use_state(False)
    errors = validate_players(draft) if submitted else {}

    async def save():
        set_submitted(True)
        if state.in_game or validate_players(draft):
            return
        set_saving(True)
        await run_action(state.update_settings(name1=draft.name1.strip(), name2=draft.name2.strip()),
            state.t("save_error"))
        set_saving(False)

    return ft.Column(tight=True, spacing=theme.Space.M,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH, controls=[
            ft.Text(state.t("players"), theme_style=theme.Text.TITLE),
            ft.TextField(key="name-1", label=state.t("player1"),
                hint_text=state.t("player1"), value=draft.name1, max_length=24,
                disabled=state.in_game or saving,
                error=state.t(errors["name1"]) if "name1" in errors else None,
                on_change=lambda e: set_draft(replace(draft, name1=e.control.value)),
                on_blur=save, on_submit=save),
            ft.TextField(key="name-2", label=state.t("player2"),
                hint_text=state.t("player2"), value=draft.name2, max_length=24,
                disabled=state.in_game or saving,
                error=state.t(errors["name2"]) if "name2" in errors else None,
                on_change=lambda e: set_draft(replace(draft, name2=e.control.value)),
                on_blur=save, on_submit=save),
            ft.Text(state.t("names_locked" if state.in_game else "names_hint"),
                theme_style=theme.Text.LABEL, color=ft.Colors.ON_SURFACE_VARIANT),
        ])
