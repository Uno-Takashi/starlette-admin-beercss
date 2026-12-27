"""From the options of the theme to Beer CSS's tokens and the stylesheet that sets them."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, field

from ._css_names import COLOR_NAMES
from ._palettes import PALETTES
from .errors import ThemeError
from .material import Colour, colour, scheme

_TOKEN = re.compile(r"[a-z][a-z0-9-]*\Z")
_NUMBER = r"(?:[+-]?\d*\.?\d+(?:e[+-]?\d+)?(?:%|deg|g?rad|turn)?|none)"
_FUNCTION_COLOR = re.compile(
    r"(?:(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch)\(|color\(\s*[a-z][a-z0-9-]*\s)"
    rf"\s*{_NUMBER}(?:(?:\s+|\s*,\s*){_NUMBER}){{2}}(?:\s*[,/]\s*{_NUMBER})?\s*\)\Z",
    re.IGNORECASE,
)
_HEX_COLOR = re.compile(r"#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})\Z", re.IGNORECASE)
_REFERENCE = re.compile(r"var\(--[a-z0-9-]+\)\Z", re.IGNORECASE)
_LENGTH = re.compile(r"(?:0|\d*\.?\d+(?:px|rem|em))\Z")


@dataclass(frozen=True, slots=True)
class Theme:
    light: Mapping[str, str] = field(default_factory=dict)
    dark: Mapping[str, str] = field(default_factory=dict)
    radius: str | None = None


def css_color(value: object) -> str:
    """A colour that is safe to write into a stylesheet."""
    text = str(value).strip()
    if text.lower() in COLOR_NAMES or any(p.match(text) for p in (_FUNCTION_COLOR, _HEX_COLOR, _REFERENCE)):
        return text
    raise ThemeError(f"{text!r} is not a CSS colour.")


def _seed(option: str, value: object) -> Colour:
    """What a scheme starts from: a colour, or the name of one of Tailwind's scales."""
    text = str(value).strip()
    if text.lower() in PALETTES:
        # The step that says best which colour a scale is.
        return colour(PALETTES[text.lower()]["600"])
    try:
        return colour(text)
    except ThemeError:
        raise ThemeError(
            f"{option}: {value!r} is not a colour to start from. Use '#0f766e', rgb(), hsl(), oklch() "
            f"or one of {', '.join(sorted(PALETTES))}."
        ) from None


def build_theme(
    *,
    accent: str | None = None,
    base: str | None = None,
    radius: str | None = None,
    tokens: Mapping[str, Mapping[str, object]] | None = None,
) -> Theme:
    """Combine the options. Single tokens win over the colours that are computed."""
    computed = scheme(_seed("accent", accent) if accent else None, _seed("base", base) if base else None)
    single = _mapping("tokens", tokens)
    if unknown := single.keys() - {"light", "dark"}:
        raise ThemeError(f"tokens has the keys 'light' and 'dark', not {', '.join(sorted(map(repr, unknown)))}.")
    light, dark = (_clean_tokens(f"tokens[{mode!r}]", single.get(mode)) for mode in ("light", "dark"))
    return Theme(
        light={**computed.light, **light},
        dark={**computed.dark, **dark},
        radius=None if radius is None else _clean_length(radius),
    )


def _mapping(option: str, value: object) -> Mapping[str, object]:
    if value is None:
        return {}
    if not isinstance(value, Mapping):
        raise ThemeError(f"{option} is a dictionary, not {value!r}.")
    return value


def _clean_tokens(option: str, tokens: object) -> dict[str, str]:
    clean = {}
    for name, value in _mapping(option, tokens).items():
        token = str(name).removeprefix("--")
        if not _TOKEN.match(token):
            raise ThemeError(f"{option}: {name!r} is not a token name.")
        try:
            clean[token] = css_color(value)
        except ThemeError as error:
            raise ThemeError(f"{option}[{name!r}]: {error}") from None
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
