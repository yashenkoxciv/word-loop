"""Word Loop design tokens and Material themes."""
import flet as ft

SEED = "#7542C8"


class Space:
    XS = 4
    S = 8
    M = 12
    L = 16
    XL = 24
    XXL = 32


class Radius:
    S = 8
    M = 12
    L = 20


class Text:
    DISPLAY = ft.TextThemeStyle.DISPLAY_SMALL
    HERO = ft.TextThemeStyle.HEADLINE_LARGE
    HEADING = ft.TextThemeStyle.HEADLINE_SMALL
    TITLE = ft.TextThemeStyle.TITLE_MEDIUM
    BODY = ft.TextThemeStyle.BODY_MEDIUM
    LABEL = ft.TextThemeStyle.LABEL_MEDIUM


class Size:
    PLAYER_HEIGHT = 146
    LIVE_PLAYER_HEIGHT = 112
    TIMER = 42
    ICON = 28
    LOGO = 48
    BORDER = 1
    ACTIVE_BORDER = 2
    ACTION = 52


MAX_CONTENT_WIDTH = 820
COMPACT_BREAKPOINT = 640


def build_theme():
    return ft.Theme(color_scheme_seed=SEED)


def build_dark_theme():
    return ft.Theme(color_scheme_seed=SEED)
