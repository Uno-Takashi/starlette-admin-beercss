# How it works

The pages of starlette-admin are written for [Tabler](https://tabler.io/), which builds on Bootstrap. This theme does not
copy them:

- **The shell, the menu, the login and the error page** are templates of the theme.
- **All other pages** are those of starlette-admin, also the 16 templates of form fields. Their markup keeps Tabler's
  class names.
- **Tabler's script stays.** Menus, dialogs and tooltips work as before. Its stylesheets are left out.

An update of starlette-admin therefore reaches the pages without a change here, as long as it uses class names that
have a style. A test finds new ones.

## The files

| File | What it is | Layer |
|---|---|---|
| `vendor/beercss.min.css` | Beer CSS, with a reset that leaves ordinary HTML alone | `beercss.*` |
| `vendor/symbols.min.css` | The names of the icons | `theme` |
| `tokens.css` | Beer CSS's tokens under the names of Tabler; fields as the browser draws them | `theme` |
| `tabler-compat.css` | The class names of Tabler and Bootstrap that starlette-admin uses | `compat`, `compat-utilities` |
| `colors.css` | More names of colours: those that starlette-admin offers for widgets and actions, and badges for own pages | `compat`, `compat-utilities` |
| `shell.css` | The top bar, the navigation, the login and the error page | `admin` |
| `parts.css` | Buttons, cards, tables, menus, dialogs, messages in Material Design | `admin` |
| `fields.css` | Outlined text fields, checkboxes, switches | `admin` |
| `widgets-compat.css` | Select2, flatpickr, the JSON viewer and editor, ApexCharts, TinyMCE | none |
| `widgets.css` | What Material Design changes in them | none |

From weak to strong the layers are `beercss`, `theme`, `compat`, `compat-utilities`, `admin`. The utilities, such as
`p-0`, win over a component. The stylesheets of the widgets are in no layer, so the rules for them are in none either and
come last.

The colours of the options are a `<style>` in the page, after these files. Without options there is none.

## Beer CSS on pages that are not written for it

Beer CSS styles elements, not only classes: a `<button>` is a filled pill, and an `<input>` is styled only inside
`<div class="field">`. The pages of starlette-admin and of its widgets have neither in mind.

- `frontend/src/beercss.css` puts Beer CSS into cascade layers when it is built, so that every other rule wins.
- `frontend/src/adapt.css` takes back what the reset does to links, lists and boxes.
- `tokens.css` gives fields, and the buttons of dialogs, menus and widgets, the style of the browser again. From there
  on, `tabler-compat.css` and `parts.css` style those with a class.

The label of a field moves onto its frame with `:has()`: only labels that belong to a field with a frame do.
