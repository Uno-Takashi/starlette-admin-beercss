import re

import pytest

from starlette_admin_beercss.domain._palettes import PALETTES
from starlette_admin_beercss.domain.errors import ThemeError
from starlette_admin_beercss.domain.material import channels_of, colour, luminance, tone
from starlette_admin_beercss.domain.theme import build_theme, css_color, render_css


def contrast(first, second):
    a, b = (luminance(channels_of(color)) for color in (first, second))
    return (max(a, b) + 0.05) / (min(a, b) + 0.05)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("#1e40af", "#1e40af"),
        ("oklch(62.3% 0.214 259.815)", "oklch(62.3% 0.214 259.815)"),
        ("rgb(1 2 3 / 50%)", "rgb(1 2 3 / 50%)"),
        ("var(--chart-1)", "var(--chart-1)"),
        (" rebeccapurple ", "rebeccapurple"),
        ("currentColor", "currentColor"),
        ("hsl(120deg, 100%, 50%, .5)", "hsl(120deg, 100%, 50%, .5)"),
        ("oklch(62% none none)", "oklch(62% none none)"),
        ("color(display-p3 1 0 0 / 50%)", "color(display-p3 1 0 0 / 50%)"),
    ],
)
def test_colours_are_accepted(value, expected):
    assert css_color(value) == expected


@pytest.mark.parametrize(
    "value",
    [
        "red;}body{display:none",
        "url(https://example.com)",
        "#12",
        "</style>",
        "",
        "expression(1)",
        "red;",
        "blu",
        "inherit",
        "rgb(red)",
        "rgb(1 2)",
        "oklch(1.2.3 0.2 200)",
        None,
        5,
    ],
)
def test_anything_else_is_refused(value):
    with pytest.raises(ThemeError):
        css_color(value)


def test_no_options_give_no_stylesheet():
    assert render_css(build_theme()) == ""


PAIRS = [
    ("on-primary", "primary"),
    ("on-primary-container", "primary-container"),
    ("on-secondary-container", "secondary-container"),
    ("on-tertiary-container", "tertiary-container"),
    ("on-surface", "surface-container-highest"),
    ("on-surface-variant", "surface-container-highest"),
    ("primary", "surface-container-low"),
    ("inverse-on-surface", "inverse-surface"),
]


@pytest.mark.parametrize("accent", [*sorted(PALETTES), "#ffff00", "#000000", "rgb(255 0 255)", "oklch(0.1 0.4 30)"])
def test_text_is_readable_whatever_the_colour(accent):
    theme = build_theme(accent=accent)
    for mode in (theme.light, theme.dark):
        for text, surface in PAIRS:
            assert contrast(mode[text], mode[surface]) >= 4.5, (text, surface)
        # The frame of a field
        assert contrast(mode["outline"], mode["surface-container-low"]) >= 3


def test_accent_gives_the_whole_scheme():
    theme = build_theme(accent="blue")
    assert theme.light.keys() == theme.dark.keys()
    assert {"primary", "secondary", "tertiary", "surface", "outline-variant"} <= theme.light.keys()
    assert "error" not in theme.light
    assert abs(colour(theme.light["primary"]).hue - colour(PALETTES["blue"]["600"]).hue) < 3


# Token, light, dark. Some tones of this red are outside of sRGB, so they are less colourful.
RED = """
primary #be0037 #ffb3b4
on-primary #ffffff #680019
primary-container #ffdada #920028
on-primary-container #41000c #ffdada
inverse-primary #ffb3b4 #be0037
secondary #864f51 #f6b6b8
on-secondary #ffffff #522124
secondary-container #ffdada #6c373a
on-secondary-container #390a10 #ffdada
tertiary #7f5700 #f0be71
on-tertiary #ffffff #432c00
tertiary-container #ffdeac #604100
on-tertiary-container #291800 #ffdeac
background #fff8f8 #181212
on-background #201a1a #e9e0e0
surface #fff8f8 #181212
on-surface #201a1a #e9e0e0
surface-dim #e1d8d8 #181212
surface-bright #fff8f8 #3f3737
surface-container-lowest #ffffff #130d0d
surface-container-low #fbf1f1 #201a1a
surface-container #f5ecec #241e1e
surface-container-high #efe6e6 #2f2828
surface-container-highest #e9e0e0 #3a3333
inverse-surface #362f2f #e9e0e0
inverse-on-surface #f8efef #362f2f
surface-variant #f0dede #524343
on-surface-variant #524343 #d4c2c2
outline #837373 #9d8d8d
outline-variant #d4c2c2 #524343
"""


def test_an_update_does_not_change_the_colours_of_an_application():
    theme = build_theme(accent="#e11d48")
    assert [f"{token} {theme.light[token]} {theme.dark[token]}" for token in theme.light] == RED.split("\n")[1:-1]


def test_base_sets_the_surfaces_only():
    theme = build_theme(base="slate")
    # A pale colour gives a paler tint than a strong one.
    assert (theme.light["surface"], theme.light["outline"]) == ("#f8f9fc", "#74777b")
    assert "primary" not in theme.light
    both = build_theme(base="slate", accent="red")
    assert both.light["surface"] == theme.light["surface"]
    assert both.light["primary"] == build_theme(accent="red").light["primary"]


def test_grey_stays_grey():
    theme = build_theme(accent="#808080")
    assert all(colour(value).chroma < 0.002 for value in theme.light.values())


def test_single_tokens_win():
    theme = build_theme(accent="blue", tokens={"light": {"--primary": "#111111", "chart-1": "red"}})
    assert theme.light["primary"] == "#111111"
    assert theme.light["chart-1"] == "red"
    assert theme.dark["primary"] == build_theme(accent="blue").dark["primary"]


@pytest.mark.parametrize("level", [0, 4, 10, 40, 50, 80, 98, 100])
def test_a_tone_has_the_same_luminance_for_every_hue(level):
    wanted = luminance(channels_of(tone(0, 0, level)))
    for hue in range(0, 360, 30):
        assert luminance(channels_of(tone(0.2, hue, level))) == pytest.approx(wanted, abs=0.006)


def test_stylesheet():
    tokens = {"light": {"primary": "#111111", "card": "#fff"}, "dark": {"primary": "#eeeeee"}}
    css = render_css(build_theme(tokens=tokens, radius="0"))
    assert css == ":root{--radius:0px;}:root:not(.dark){--primary:#111111;--card:#fff;}:root.dark{--primary:#eeeeee;}"


@pytest.mark.parametrize(
    ("options", "message"),
    [
        ({"accent": "bleu"}, "accent: 'bleu' is not a colour to start from."),
        ({"accent": "color(srgb 1 0 0)"}, "accent: 'color(srgb 1 0 0)' is not a colour to start from."),
        ({"accent": "oklch(1.2.3 0.2 200)"}, "accent: "),
        ({"accent": 5}, "accent: 5 is not a colour to start from."),
        ({"base": "nope"}, "base: 'nope' is not a colour to start from."),
        ({"radius": "1rem;}"}, "radius must be a length such as '0.5rem', not '1rem;}'."),
        ({"radius": 5}, "radius must be a length"),
        ({"tokens": "red"}, "tokens is a dictionary, not 'red'."),
        ({"tokens": {"night": {}, 5: {}}}, "tokens has the keys 'light' and 'dark', not 'night', 5."),
        ({"tokens": {"light": "red"}}, "tokens['light'] is a dictionary, not 'red'."),
        ({"tokens": {"dark": {"bad name": "red"}}}, "tokens['dark']: 'bad name' is not a token name."),
        ({"tokens": {"light": {"x{}": "red"}}}, "tokens['light']: 'x{}' is not a token name."),
        ({"tokens": {"light": {"x\n": "red"}}}, "is not a token name."),
        ({"tokens": {"light": {5: "red"}}}, "tokens['light']: 5 is not a token name."),
        ({"tokens": {"light": {"card": "blu"}}}, "tokens['light']['card']: 'blu' is not a CSS colour."),
        ({"tokens": {"light": {"card": None}}}, "tokens['light']['card']: 'None' is not a CSS colour."),
    ],
)
def test_mistakes_are_reported(options, message):
    with pytest.raises(ThemeError, match=re.escape(message)):
        build_theme(**options)


@pytest.mark.parametrize(
    ("same", "expected"),
    [
        # Red, green and blue of sRGB, with the contrast that WCAG gives them on white
        (
            [
                "#ff0000",
                "#f00",
                "rgb(255, 0, 0)",
                "hsl(0 100% 50%)",
                "oklch(62.8% 0.2577 29.23)",
                "oklch(0.628 64.4% 29.23deg)",
            ],
            4.0,
        ),
        (["#00ff00", "#0F0", "rgb(0 255 0)", "hsl(120deg, 100%, 50%)", "oklch(86.64% 0.2948 142.5)"], 1.37),
        (["#0000ff", "#00f", "hsl(240 100% 50%)", "oklch(0.452 78.3% 264.05deg)"], 8.59),
        (["#000", "oklch(0 0 none)"], 21),
    ],
)
def test_colours_in_every_notation(same, expected):
    for color in same:
        assert contrast(color, "#ffffff") == pytest.approx(expected, abs=0.02), color
