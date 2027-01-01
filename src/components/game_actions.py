"""Immediate current-player victory, pause and leaving an unfinished game."""
import flet as ft
import theme
from components.feedback import run_action
from state import StateContext


@ft.component
def GameActions():
    state = ft.use_context(StateContext)
    leaving, set_leaving = ft.use_state(False)
    was_running, set_was_running = ft.use_state(False)

    def ask_leave():
        if state.saving:
            return
        set_was_running(state.phase == "playing")
        state.pause()
        set_leaving(True)

    def cancel():
        set_leaving(False)
        if was_running:
            state.resume()

    async def claim_win():
        await run_action(state.finish(), state.t("save_error"))

    def leave():
        set_leaving(False)
        state.new_game()

    ft.use_dialog(ft.AlertDialog(
        modal=True,
        title=ft.Text(state.t("abandon_title")),
        content=ft.Text(state.t("abandon_hint")),
        on_dismiss=cancel,
        actions=[
            ft.TextButton(state.t("cancel"), on_click=cancel),
            ft.FilledButton(state.t("leave"), key="confirm-result", on_click=leave),
        ],
    ) if leaving else None)

    return ft.Column(tight=True, spacing=theme.Space.XS,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH, controls=[
            ft.FilledButton(state.t("claim"), key="claim-win", height=theme.Size.ACTION,
                icon=ft.Icons.LOOP, on_click=claim_win, disabled=state.saving),
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                ft.OutlinedButton(state.t("resume" if state.phase == "paused" else "pause"),
                    key="pause-resume", disabled=state.saving,
                    on_click=state.resume if state.phase == "paused" else state.pause),
                ft.TextButton(state.t("abandon"), on_click=ask_leave, disabled=state.saving),
            ]),
        ])
