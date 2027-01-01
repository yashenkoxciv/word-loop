"""Starting-word selection, a custom word draft and setup instructions."""
from dataclasses import replace
import flet as ft
import theme
from data import CATEGORIES
from game import valid_word
from models import WordDraft
from state import StateContext


@ft.component
def Setup():
    state = ft.use_context(StateContext)
    page = ft.context.page
    draft, set_draft = ft.use_state(WordDraft())
    submitted, set_submitted = ft.use_state(False)

    def use_word():
        set_submitted(True)
        if valid_word(draft.word):
            state.custom_word(draft.word)
            set_draft(WordDraft())
            set_submitted(False)

    return ft.Column(tight=True, spacing=theme.Space.M,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH, controls=[
            ft.Row(controls=[
                ft.Dropdown(key="category", expand=True, label=state.t("category"),
                    value=state.category if state.category in CATEGORIES else None,
                    options=[ft.DropdownOption(key=c, text=state.t(c)) for c in CATEGORIES],
                    on_select=lambda e: state.suggest(e.control.value)),
                ft.IconButton(ft.Icons.SHUFFLE, tooltip=state.t("shuffle"),
                    on_click=lambda: state.suggest()),
            ]),
            ft.TextField(key="custom-word", label=state.t("custom_word"),
                value=draft.word, max_length=40,
                error=state.t("word_error") if submitted and not valid_word(draft.word) else None,
                on_change=lambda e: set_draft(replace(draft, word=e.control.value)),
                on_submit=use_word,
                suffix=ft.TextButton(state.t("use_word"), on_click=use_word)),
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                ft.Text(state.t("players"), theme_style=theme.Text.TITLE, expand=True),
                ft.TextButton(state.t("edit_names"), on_click=lambda: page.navigate("/settings")),
            ]),
            ft.Text(state.t("start_hint"), theme_style=theme.Text.BODY,
                color=ft.Colors.ON_SURFACE_VARIANT),
        ])


@ft.component
def Rules():
    state = ft.use_context(StateContext)
    return ft.Container(padding=theme.Space.L, border_radius=theme.Radius.M,
        bgcolor=ft.Colors.SURFACE_CONTAINER,
        content=ft.Column(tight=True, spacing=theme.Space.S, controls=[
            ft.Text(state.t("rules_title"), theme_style=theme.Text.TITLE,
                color=ft.Colors.ON_SURFACE),
            ft.Text(state.t("rules"), theme_style=theme.Text.BODY,
                color=ft.Colors.ON_SURFACE),
            ft.Text(state.t("pace_rules"), theme_style=theme.Text.LABEL,
                color=ft.Colors.ON_SURFACE_VARIANT),
        ]))
