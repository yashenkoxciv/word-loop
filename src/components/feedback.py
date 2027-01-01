"""One boundary for expected action errors."""
import logging
import flet as ft

log = logging.getLogger(f"app.{__name__}")


async def run_action(action, error: str):
    page = ft.context.page
    try:
        return True, await action
    except Exception:
        log.exception("Action failed")
        page.show_dialog(ft.SnackBar(ft.Text(error)))
        return False, None
