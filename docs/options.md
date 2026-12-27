# Options

```python
from starlette_admin_beercss import BeerCssTheme

theme = BeerCssTheme(
    accent="teal",
    base="slate",
    radius="0.5rem",
    tokens={"light": {"primary": "#0f766e"}},
    color_scheme="auto",
)
```

| Option | Meaning |
|---|---|
| `accent` | The colour that the scheme is computed from: a name from the list below, or a CSS colour |
| `base` | The colour that tints backgrounds, text and borders. Without it, the accent does |
| `radius` | The corners of cards, as a CSS length: `"0"`, `"6px"`, `"0.5rem"`. Those of fields, menus and dialogs follow |
| `tokens` | Single tokens for `"light"` and `"dark"`. They win over `accent` and `base` |
| `color_scheme` | `"auto"`: each user chooses between light, dark and the system. `"light"` or `"dark"`: fixed, without the menu |

Without options the theme has Beer CSS's own colours. A value that is not known, or not safe in a stylesheet, raises a
`ThemeError` when the application starts.

## Colours

The names are those of Tailwind CSS: `red`, `orange`, `amber`, `yellow`, `lime`, `green`, `emerald`, `teal`, `cyan`,
`sky`, `blue`, `indigo`, `violet`, `purple`, `fuchsia`, `pink`, `rose`, and the greys `slate`, `gray`, `zinc`,
`neutral`, `stone`, `mauve`, `olive`, `mist` and `taupe`.

An accent can also be `"#0f766e"`, `"rgb(15 118 110)"`, `"hsl(175 77% 26%)"` or `"oklch(51% 0.09 186)"`.

The scheme keeps the hue of the accent and changes its lightness, so a button is not exactly the colour that was given. Text
has a contrast of at least 4.5:1 on its background, and the frame of a field 3:1. For an exact colour, use `tokens`;
its contrast is then up to you.

## Tokens

The tokens are the CSS variables of Beer CSS, without the two dashes: `primary`, `on-primary`, `primary-container`,
`on-primary-container`, `inverse-primary`, `secondary`, `on-secondary`, `secondary-container`,
`on-secondary-container`, `tertiary`, `on-tertiary`, `tertiary-container`, `on-tertiary-container`, `error`,
`on-error`, `error-container`, `on-error-container`, `background`, `on-background`, `surface`, `on-surface`,
`surface-dim`, `surface-bright`, `surface-container-lowest`, `surface-container-low`, `surface-container`,
`surface-container-high`, `surface-container-highest`, `inverse-surface`, `inverse-on-surface`, `surface-variant`,
`on-surface-variant`, `outline`, `outline-variant`, and from this theme `success`, `on-success`, `success-container`,
`on-success-container`, `warning`, `on-warning`, `warning-container`, `on-warning-container`, `info`, `on-info`,
`info-container` and `on-info-container`.

A value is a colour with a name such as `teal`, a hexadecimal one, a `var()` without a fallback, or numbers in `rgb()`,
`hsl()`, `hwb()`, `lab()`, `lch()`, `oklab()`, `oklch()` or `color()`. Anything else, such as `color-mix()` or
`light-dark()`, raises a `ThemeError`.

In an own stylesheet they are `var(--primary)` and so on. A name that is not in this list raises no error.

## Icons

The theme draws the icons of starlette-admin with [Material Symbols](https://fonts.google.com/icons). Every one of them
has a class for your views, with underscores as in its name:

```python
admin.add_view(ModelView(Book, icon="symbol symbol-menu_book"))
```

Add `symbol-fill` for the filled form. Font Awesome, which starlette-admin brings along, still works:
`icon="fa fa-users"`.

To change single icons of starlette-admin, subclass the icon set:

```python
from starlette_admin_beercss import BeerCssIcons, BeerCssTheme


class ShopIcons(BeerCssIcons):
    icons = {**BeerCssIcons.icons, "list.new": "symbol symbol-add_shopping_cart"}


class ShopTheme(BeerCssTheme):
    def get_icon_set(self):
        return ShopIcons()
```

`BeerCssClasses`, the class names for buttons, tables and dialogs, can be changed in the same way with `get_class_map`.
