"""From the options of the theme to Beer CSS's tokens and the stylesheet that sets them."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, field

from ._palettes import PALETTES
from .errors import ThemeError
from .material import Colour, colour, scheme

_TOKEN = re.compile(r"[a-z][a-z0-9-]*\Z")
_FUNCTION_COLOR = re.compile(
    r"(?:oklch|oklab|lch|lab|hsl|hsla|hwb|rgb|rgba|color)\([a-z0-9.,%/+\s-]+\)\Z", re.IGNORECASE
)
_HEX_COLOR = re.compile(r"#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})\Z", re.IGNORECASE)
_REFERENCE = re.compile(r"var\(--[a-z0-9-]+\)\Z", re.IGNORECASE)
_NAME = re.compile(r"[a-z]+\Z", re.IGNORECASE)
_LENGTH = re.compile(r"(?:0|\d*\.?\d+(?:px|rem|em))\Z")
_MODES = {"light", "dark"}


@dataclass(frozen=True, slots=True)
class Theme:
    light: Mapping[str, str] = field(default_factory=dict)
    dark: Mapping[str, str] = field(default_factory=dict)
    radius: str | None = None


def css_color(value: object) -> str:
    """A colour that is safe to write into a stylesheet."""
    text = str(value).strip()
    if any(pattern.match(text) for pattern in (_FUNCTION_COLOR, _HEX_COLOR, _REFERENCE, _NAME)):
        return text
    raise ThemeError(f"{text!r} is not a CSS colour.")


def seed(value: str) -> Colour:
    """What a scheme starts from: a colour, or the name of one of Tailwind's scales."""
    text = str(value).strip()
    if not _NAME.match(text):
        return colour(text)
    try:
        # The step that says best which colour a scale is.
        return colour(PALETTES[text.lower()]["600"])
    except KeyError:
        raise ThemeError(f"{text!r} is not a known colour. Known: {', '.join(sorted(PALETTES))}.") from None


def build_theme(
    *,
    accent: str | None = None,
    base: str | None = None,
    radius: str | None = None,
    tokens: Mapping[str, Mapping[str, object]] | None = None,
) -> Theme:
    """Combine the options. Single tokens win over the colours that are computed."""
    computed = scheme(seed(accent) if accent else None, seed(base) if base else None)
    single = tokens or {}
    if unknown := single.keys() - _MODES:
        raise ThemeError(f"`tokens` has the keys 'light' and 'dark', not {', '.join(map(repr, sorted(unknown)))}.")
    return Theme(
        light={**computed.light, **_clean_tokens(single.get("light", {}))},
        dark={**computed.dark, **_clean_tokens(single.get("dark", {}))},
        radius=None if radius is None else _clean_length(radius),
    )


def _clean_tokens(tokens: Mapping[str, object]) -> dict[str, str]:
    clean = {}
    for name, value in tokens.items():
        token = name.removeprefix("--")
        if not _TOKEN.match(token):
            raise ThemeError(f"{name!r} is not a token name.")
        clean[token] = css_color(value)
    return clean


def _clean_length(value: str) -> str:
    length = str(value).strip()
    if not _LENGTH.match(length):
        raise ThemeError(f"radius must be a length such as '0.5rem', not {length!r}.")
    # A stylesheet calculates with it, and there a zero needs a unit.
    return "0px" if length == "0" else length


def render_css(theme: Theme) -> str:
    """The stylesheet for a theme. A token for one mode only keeps Beer CSS's value in the other."""

    def block(selector: str, declarations: Mapping[str, str]) -> str:
        body = "".join(f"--{name}:{value};" for name, value in declarations.items())
        return f"{selector}{{{body}}}" if body else ""

    return (
        block(":root", {"radius": theme.radius} if theme.radius else {})
        + block(":root:not(.dark)", theme.light)
        + block(":root.dark", theme.dark)
    )
