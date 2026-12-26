# Contract: Public API

Anything that is not listed here is internal and may change.

## `starlette_admin_beercss.BeerCssTheme`

All options are keywords and optional. Without any, the theme has Beer CSS's own colours.

| Option | Type | Meaning |
|---|---|---|
| `accent` | `str` | The colour that the scheme is computed from: a name of Tailwind (`"teal"`), `#0f766e`, `rgb()`, `hsl()` or `oklch()` |
| `base` | `str` | The colour that tints backgrounds, text and borders. Without it, the accent does |
| `radius` | `str` | Corners of cards as a CSS length. Those of fields, menus and dialogs follow |
| `tokens` | `{"light": {...}, "dark": {...}}` | Single tokens of Beer CSS by name, such as `{"light": {"primary": "#0f766e"}}` |
| `color_scheme` | `"auto"`, `"light"`, `"dark"` | `"auto"` lets each user choose |

A value that cannot be used raises `ThemeError`, a `ValueError`.

## Icons

`symbol symbol-NAME` for any name of [Material Symbols](https://fonts.google.com/icons), with underscores as there, and
`symbol-fill` for the filled form. The classes of Font Awesome that core has keep working.

`BeerCssIcons` and `BeerCssClasses` are the icon set and the class map, for subclasses.

## Templates

The blocks of core's `base.html`, `layout.html` and `login.html`.

## Tokens

The tokens of Beer CSS (`--primary`, `--surface-container`, ...) and those of Tabler that `tokens.css` sets
(`--tblr-*`).
