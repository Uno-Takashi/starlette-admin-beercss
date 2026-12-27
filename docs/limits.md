# Limits

## What still looks different from Material Design

| | Why |
|---|---|
| Switches, lists and read-only values have their label above, not on a frame | They have no frame |
| Names in a cell with several relations have the space before the comma | The markup of starlette-admin |
| Icons of Font Awesome, which a view can still use, are filled, and Material Symbols are lines | Two sets of icons |
| The bar of the JSON editor is dark in light mode | Its icons are white pictures |
| Tooltips and calendars open without the motion of Material Design | They belong to Tabler and flatpickr |

## What is not included

| Not included | Instead |
|---|---|
| Class names of Tabler and Bootstrap that starlette-admin does not use itself | Classes of Beer CSS, or an own stylesheet |
| A colour for every name of Tabler on a `badge` | `primary`, `success`, `info`, `warning` and `danger` have one, after `bg-` and after `text-bg-`. The others, such as `bg-green`, are shown as a grey badge |
| Styles for plugins | They work as far as they use the class names of starlette-admin. None was tested |
| Languages that are written from right to left | starlette-admin has none and never sets `dir`. Not tested |
| A strict Content Security Policy | starlette-admin itself has scripts and styles in its pages |

The font of the icons has 464 kB. Browsers load it once and keep it.

## What comes from starlette-admin

These are the same with its own theme:

- TinyMCE is loaded from cdn.jsdelivr.net, when a page has such a field.
- axe finds faults in the markup of lists, forms and widgets, such as fields of Select2 and flatpickr without a name.
  The tests make sure that the theme adds none.
- The numbers on the bars of a narrow chart overlap.

The theme is tested with starlette-admin 1.0.5. A later version can bring markup that the theme has no style for yet: such
parts work, and look plain.

Browsers older than those in [Installation](installation.md#requirements) are not supported.
