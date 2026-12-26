"""`BeerCssTheme`: the theme passed to `Admin(theme=...)`.

It replaces the shell and the login page, and keeps every other core template. Those are written for Tabler, so
Tabler's scripts stay, and `css/tabler-compat.css` styles the class names that remain literal in them.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any, Literal, get_args

from markupsafe import Markup
from starlette.requests import Request
from starlette_admin.theme import BaseTheme, ClassMap, IconSet

from . import __version__
from .classes import BeerCssClasses
from .domain.errors import ThemeError
from .domain.theme import build_theme, render_css
from .icons import BeerCssIcons

ColorScheme = Literal["auto", "light", "dark"]


@dataclass(frozen=True)
class BeerCssConfig:
    """What the templates read through the `theme_config` global."""

    color_scheme: ColorScheme
    css: Markup
    version: str = __version__
    """Part of the addresses of the files, so that browsers load them again after an update."""


class BeerCssTheme(BaseTheme):
    """starlette-admin in the design of Beer CSS."""

    name = "beercss"
    package = "starlette_admin_beercss"

    def __init__(
        self,
        *,
        accent: str | None = None,
        base: str | None = None,
        radius: str | None = None,
        tokens: Mapping[str, Mapping[str, object]] | None = None,
        color_scheme: ColorScheme = "auto",
    ) -> None:
        """All options are optional; without any the theme has Beer CSS's own colours.

        Args:
            accent: The colour that the scheme is computed from, such as `"teal"` or `"#0f766e"`.
            base: The colour that tints backgrounds, text and borders. Without it, the accent does.
            radius: Corners of cards as a CSS length. Those of fields, menus and dialogs follow.
            tokens: Single tokens of Beer CSS per mode, such as `{"light": {"primary": "#0f766e"}}`.
            color_scheme: `"auto"` lets each user choose; the others are fixed.

        Raises:
            ThemeError: An option has a value that is not known or not safe in a stylesheet.
        """
        if color_scheme not in get_args(ColorScheme):
            raise ThemeError(f"color_scheme must be one of {', '.join(get_args(ColorScheme))}, not {color_scheme!r}.")
        # `render_css` only writes values that `build_theme` has checked, so they cannot close the <style>.
        css = Markup(render_css(build_theme(accent=accent, base=base, radius=radius, tokens=tokens)))  # noqa: S704
        self.config = BeerCssConfig(color_scheme=color_scheme, css=css)

    def get_icon_set(self) -> IconSet:
        return BeerCssIcons()

    def get_class_map(self) -> ClassMap:
        return BeerCssClasses()

    def html_attrs(self, request: Request) -> dict[str, str]:
        if self.config.color_scheme == "auto":
            return {}
        return {"data-forced-theme": self.config.color_scheme}

    def template_globals(self) -> dict[str, Any]:
        return {"theme_config": self.config}
