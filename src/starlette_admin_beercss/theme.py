"""`BeerCssTheme`: the theme passed to `Admin(theme=...)`.

It replaces the shell and the login page, and keeps every other core template. Those are written for Tabler, so
Tabler's scripts stay, and `css/tabler-compat.css` styles the class names that remain literal in them.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal, get_args

from starlette.requests import Request
from starlette_admin.theme import BaseTheme, ClassMap, IconSet

from . import __version__
from .classes import BeerCssClasses
from .domain.errors import ThemeError
from .icons import BeerCssIcons

ColorScheme = Literal["auto", "light", "dark"]


@dataclass(frozen=True)
class BeerCssConfig:
    """What the templates read through the `theme_config` global."""

    color_scheme: ColorScheme
    version: str = __version__
    """Part of the addresses of the files, so that browsers load them again after an update."""


class BeerCssTheme(BaseTheme):
    """starlette-admin in the design of Beer CSS."""

    name = "beercss"
    package = "starlette_admin_beercss"

    def __init__(self, *, color_scheme: ColorScheme = "auto") -> None:
        """All options are optional.

        Args:
            color_scheme: `"auto"` lets each user choose; the others are fixed.

        Raises:
            ThemeError: An option has a value that is not known.
        """
        if color_scheme not in get_args(ColorScheme):
            raise ThemeError(f"color_scheme must be one of {', '.join(get_args(ColorScheme))}, not {color_scheme!r}.")
        self.config = BeerCssConfig(color_scheme=color_scheme)

    def get_class_map(self) -> ClassMap:
        return BeerCssClasses()

    def get_icon_set(self) -> IconSet:
        return BeerCssIcons()

    def html_attrs(self, request: Request) -> dict[str, str]:
        if self.config.color_scheme == "auto":
            return {}
        return {"data-forced-theme": self.config.color_scheme}

    def template_globals(self) -> dict[str, Any]:
        return {"theme_config": self.config}
