"""Colour schemes of Material Design 3 from one colour: a few hues, each in fixed tones.

A tone is the lightness L* of CIELAB, which depends on the luminance alone. So the contrast of two tones is
the same for every colour, and the text of a scheme is readable whatever colour it starts from.
"""

import colorsys
import math
import re
from collections.abc import Mapping
from functools import lru_cache
from typing import NamedTuple

from .errors import ThemeError

Channels = tuple[float, float, float]

_HEX = re.compile(r"#([0-9a-f]{3}|[0-9a-f]{6})\Z", re.IGNORECASE)
_RGB = re.compile(r"(?:rgb\(\s*)?(\d{1,3})[ ,]+(\d{1,3})[ ,]+(\d{1,3})\s*\)?\Z")
_HSL = re.compile(r"hsl\(\s*(\d*\.?\d+)(?:deg)?[\s,]+(\d*\.?\d+)%[\s,]+(\d*\.?\d+)%\s*\)\Z")
_OKLCH = re.compile(r"oklch\(\s*([\d.]+)(%?)\s+([\d.]+)(%?)\s+([\d.]+)(?:deg)?\s*\)\Z")

# Token: palette, tone in the light scheme, tone in the dark one
_ROLES = {
    "primary": ("primary", 40, 80),
    "on-primary": ("primary", 100, 20),
    "primary-container": ("primary", 90, 30),
    "on-primary-container": ("primary", 10, 90),
    "inverse-primary": ("primary", 80, 40),
    "secondary": ("secondary", 40, 80),
    "on-secondary": ("secondary", 100, 20),
    "secondary-container": ("secondary", 90, 30),
    "on-secondary-container": ("secondary", 10, 90),
    "tertiary": ("tertiary", 40, 80),
    "on-tertiary": ("tertiary", 100, 20),
    "tertiary-container": ("tertiary", 90, 30),
    "on-tertiary-container": ("tertiary", 10, 90),
    "background": ("neutral", 98, 6),
    "on-background": ("neutral", 10, 90),
    "surface": ("neutral", 98, 6),
    "on-surface": ("neutral", 10, 90),
    "surface-dim": ("neutral", 87, 6),
    "surface-bright": ("neutral", 98, 24),
    "surface-container-lowest": ("neutral", 100, 4),
    "surface-container-low": ("neutral", 96, 10),
    "surface-container": ("neutral", 94, 12),
    "surface-container-high": ("neutral", 92, 17),
    "surface-container-highest": ("neutral", 90, 22),
    "inverse-surface": ("neutral", 20, 90),
    "inverse-on-surface": ("neutral", 95, 20),
    "surface-variant": ("neutral-variant", 90, 30),
    "on-surface-variant": ("neutral-variant", 30, 80),
    "outline": ("neutral-variant", 50, 60),
    "outline-variant": ("neutral-variant", 80, 30),
}


class Colour(NamedTuple):
    """Chroma and hue of OKLCH. The lightness is the part that a tone decides."""

    chroma: float
    hue: float


class Scheme(NamedTuple):
    light: Mapping[str, str]
    dark: Mapping[str, str]


def _from_oklch(lightness: float, chroma: float, hue: float) -> Channels:
    a, b = chroma * math.cos(math.radians(hue)), chroma * math.sin(math.radians(hue))
    long = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
    medium = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
    short = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (
        4.0767416621 * long - 3.3077115913 * medium + 0.2309699292 * short,
        -1.2684380046 * long + 2.6097574011 * medium - 0.3413193965 * short,
        -0.0041960863 * long - 0.7034186147 * medium + 1.7076147010 * short,
    )


def _to_colour(red: float, green: float, blue: float) -> Colour:
    long = (0.4122214708 * red + 0.5363325363 * green + 0.0514459929 * blue) ** (1 / 3)
    medium = (0.2119034982 * red + 0.6806995451 * green + 0.1073969566 * blue) ** (1 / 3)
    short = (0.0883024619 * red + 0.2817188376 * green + 0.6299787005 * blue) ** (1 / 3)
    a = 1.9779984951 * long - 2.4285922050 * medium + 0.4505937099 * short
    b = 0.0259040371 * long + 0.7827717662 * medium - 0.8086757660 * short
    return Colour(math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360)


def _linear(channel: float) -> float:
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(channels: Channels) -> float:
    """Relative luminance (WCAG) of linear sRGB."""
    red, green, blue = channels
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def channels_of(text: str) -> Channels:
    """Linear sRGB of a colour in hexadecimal, `rgb()`, `hsl()` or `oklch()` notation."""
    text = text.strip()
    if match := _OKLCH.match(text.replace("none", "0")):
        return _from_oklch(
            float(match[1]) / (100 if match[2] else 1),
            float(match[3]) * (0.004 if match[4] else 1),
            float(match[5]),
        )
    if match := _HEX.match(text):
        size = len(match[1]) // 3
        values = [int(match[1][i * size : (i + 1) * size] * (3 - size), 16) / 255 for i in range(3)]
    elif match := _RGB.match(text):
        values = [min(int(value), 255) / 255 for value in match.groups()]
    elif match := _HSL.match(text):
        hue, saturation, lightness = (float(value) for value in match.groups())
        values = list(colorsys.hls_to_rgb(hue / 360, min(lightness, 100) / 100, min(saturation, 100) / 100))
    else:
        raise ThemeError(f"{text!r} is not a colour to start from. Use '#0f766e', rgb(), hsl() or oklch().")
    red, green, blue = (_linear(value) for value in values)
    return red, green, blue


def colour(text: str) -> Colour:
    return _to_colour(*channels_of(text))


def _hexadecimal(channels: Channels) -> str:
    def encode(value: float) -> int:
        value = min(max(value, 0.0), 1.0)
        return round(255 * (12.92 * value if value <= 0.0031308 else 1.055 * value ** (1 / 2.4) - 0.055))

    return "#" + "".join(f"{encode(value):02x}" for value in channels)


def tone(chroma: float, hue: float, level: float) -> str:
    """The colour of this hue whose L* is `level`, with as much of the chroma as sRGB can show there."""
    wanted = ((level + 16) / 116) ** 3 if level > 8 else level / 903.3

    def at(part: float) -> Channels:
        low, high = 0.0, 1.1
        for _ in range(24):
            middle = (low + high) / 2
            if luminance(_from_oklch(middle, part, hue)) < wanted:
                low = middle
            else:
                high = middle
        return _from_oklch(high, part, hue)

    def fits(channels: Channels) -> bool:
        return all(-0.0005 <= value <= 1.0005 for value in channels)

    found = at(chroma)
    if not fits(found):
        low, high = 0.0, chroma
        for _ in range(12):
            middle = (low + high) / 2
            low, high = (middle, high) if fits(at(middle)) else (low, middle)
        found = at(low)
    return _hexadecimal(found)


@lru_cache(maxsize=64)
def scheme(accent: Colour | None = None, base: Colour | None = None) -> Scheme:
    """The tokens that follow from the accent, and from the colour that tints the surfaces."""
    palettes: dict[str, Colour] = {}
    if accent:
        palettes["primary"] = accent
        palettes["secondary"] = Colour(accent.chroma / 3, accent.hue)
        palettes["tertiary"] = Colour(accent.chroma / 2, (accent.hue + 60) % 360)
    if neutral := base or accent:
        palettes["neutral"] = Colour(min(neutral.chroma / 12, 0.01), neutral.hue)
        palettes["neutral-variant"] = Colour(min(neutral.chroma / 6, 0.02), neutral.hue)
    light, dark = {}, {}
    for token, (name, day, night) in _ROLES.items():
        if name in palettes:
            light[token], dark[token] = tone(*palettes[name], day), tone(*palettes[name], night)
    return Scheme(light, dark)
