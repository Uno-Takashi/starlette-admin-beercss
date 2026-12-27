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

`BeerCssClasses` and `BeerCssIcons` are the class map and the icon set, for subclasses. `get_class_map()` and `get_icon_set()`
return them.

## Templates

The blocks of core's `base.html`, `layout.html` and `login.html` keep their names and their purpose. A template of an
application can extend `@theme/base.html`, `@theme/layout.html` and `@theme/login.html`.

## Icons

`symbol symbol-NAME` for any name of [Material Symbols](https://fonts.google.com/icons), with underscores as there, and
`symbol-fill` for the filled form. The classes of Font Awesome that core brings along keep working.

## Tokens

The tokens that `docs/options.md` lists, as an option and as variables such as `var(--primary)` in the stylesheet of an
application. The variables `--tblr-*` and the stylesheets themselves are internal.
