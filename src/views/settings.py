"""Language preferences, appearance and player names."""
import flet as ft
import theme
from components.data_gate import DataGate
from components.feedback import run_action
from components.player_names import PlayerNames
from components.screen import Screen
from state import StateContext


@ft.component
def SettingsScreen():
    state = ft.use_context(StateContext)

    async def english():
        await run_action(state.update_settings(language="en"), state.t("save_error"))

    async def russian():
        await run_action(state.update_settings(language="ru"), state.t("save_error"))

    async def kazakh():
        await run_action(state.update_settings(language="kk"), state.t("save_error"))

    async def change_theme(e):
        await run_action(state.update_settings(theme=e.control.value), state.t("save_error"))

    if state.status != "ready":
        return Screen(state.t("settings"), DataGate(), tab="/settings")
    return Screen(state.t("settings"), tab="/settings", body=ft.ListView(
        expand=True, spacing=theme.Space.XL, controls=[
            ft.Container(height=theme.Space.XS),
            ft.Column(tight=True, spacing=theme.Space.S, controls=[
                ft.Text(state.t("language"), theme_style=theme.Text.TITLE),
                ft.Row(controls=[
                    ft.FilledButton("English", key="language-en", expand=True, on_click=english)
                    if state.settings.language == "en" else
                    ft.OutlinedButton("English", key="language-en", expand=True, on_click=english),
                    ft.FilledButton("Русский", key="language-ru", expand=True, on_click=russian)
                    if state.settings.language == "ru" else
                    ft.OutlinedButton("Русский", key="language-ru", expand=True, on_click=russian),
                    ft.FilledButton("Қазақша", key="language-kk", expand=True, on_click=kazakh)
                    if state.settings.language == "kk" else
                    ft.OutlinedButton("Қазақша", key="language-kk", expand=True, on_click=kazakh),
                ]),
            ]),
            ft.Dropdown(key="appearance", label=state.t("appearance"), value=state.settings.theme,
                options=[ft.DropdownOption(key=k, text=state.t(k)) for k in ("system", "light", "dark")],
                on_select=change_theme),
            PlayerNames(),
            ft.Container(padding=theme.Space.L, border_radius=theme.Radius.L,
                bgcolor=ft.Colors.SECONDARY_CONTAINER,
                content=ft.Column(tight=True, spacing=theme.Space.S, controls=[
                    ft.Text(state.t("local_data"), theme_style=theme.Text.TITLE,
                        color=ft.Colors.ON_SECONDARY_CONTAINER),
                    ft.Text(state.t("local_hint"), color=ft.Colors.ON_SECONDARY_CONTAINER),
                ])),
            ft.Container(height=theme.Space.L),
        ]))
