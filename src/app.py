"""The App component: provides contexts and declares the routes.

App-wide state goes here too: create it once with `ft.use_state` and provide it
with a context, so screens read it with `ft.use_context`.
"""

import asyncio
import theme
from state import AppState, StateContext
from storage import Storage
from views.history import HistoryScreen
from views.details import DetailsScreen
from views.settings import SettingsScreen
from components.screen import CompactContext
from views.home import HomeScreen

import flet as ft

# Each route's component returns a Screen (a View). Child routes stack on top of
# their parent, so back (button, gesture, system) returns to the parent.
ROUTES = [
    ft.Route(component=HomeScreen),
    ft.Route(path="history", component=HistoryScreen, children=[
        ft.Route(path=":id", component=DetailsScreen),
    ]),
    ft.Route(path="settings", component=SettingsScreen),
]


def is_compact(width) -> bool:
    return not width or width < theme.COMPACT_BREAKPOINT


@ft.component
def App():
    page = ft.context.page
    compact, set_compact = ft.use_state(lambda: is_compact(page.width))
    state, _ = ft.use_state(lambda: AppState(Storage()))
    ft.use_effect(state.load, [])

    async def ticker():
        while True:
            await asyncio.sleep(0.1)
            state.tick()

    def sync_theme():
        page.theme_mode = {"system": ft.ThemeMode.SYSTEM, "light": ft.ThemeMode.LIGHT,
                           "dark": ft.ThemeMode.DARK}[state.settings.theme]

    ft.use_effect(ticker, [])
    ft.use_effect(sync_theme, [state.settings.theme])

    def watch_width():
        def on_resize(e):
            set_compact(is_compact(e.width))

        page.on_resize = on_resize
        return lambda: setattr(page, "on_resize", None)

    ft.use_effect(watch_width, [])

    return StateContext(state, lambda: CompactContext(
        compact, lambda: ft.Router(ROUTES, manage_views=True)))
