# Changelog

The versions follow [Semantic Versioning](https://semver.org/).

## 1.0.0 (2026-12-27)

### Added

- Python 3.15 is tested

### Changed

- The files of the theme are in a folder of their own, `static/starlette_admin_beercss/`. A `css/shell.css` in the
  `static_dir` of an application does not replace the theme's any more. To replace it on purpose, put the file at
  `starlette_admin_beercss/css/shell.css` in that folder
- Every version of starlette-admin 1 from 1.0.5 is accepted, not only 1.0
- An error about an option says which one it is, such as `tokens['light']['card']: 'blu' is not a CSS colour.`

### Fixed

- The menu for the colour scheme also works in browsers that refuse to store the choice. It then lasts until the next
  page
- The menu shows the colour scheme that was chosen in another window, and a page that the browser kept ("Back") is up
  to date again
- On a phone the menu closes with a click on a link and when the Tab key leaves it, and takes the keyboard focus when
  it opens, also with animations
- A page on paper has no empty column for the menu, and a page with the dark scheme prints dark text on white
- Icons, switches, badges and filled buttons are printed, and icons, checkboxes and switches can be seen in the
  contrast themes of a system ("forced colours")
- Several `StatWidget`s with charts stay in one row, also after the window became smaller. On a phone two share a row
- `StatWidget(color=…)` and the classes `text-…` take all colour names of Tabler, such as `azure` and `purple`, and
  `secondary`. `btn-info`, `btn-warning` and the buttons `btn-outline-…` have a style
- The small chart of a `StatWidget` has the colour of its text in every notation, and follows the colour scheme
- Titles of the axes, rings and heat maps of a chart can be read on a dark page
- Words that a search has found can be read on a dark page, and the hint in a field for several values is darker
- The link "Skip to main content" is no longer behind the top bar
- A wrong number in a colour, a word that is no colour, `None` and other wrong types in `tokens` raise a `ThemeError`.
  The same for an accent such as `oklch(1.2.3 0.2 200)`, and a dark, strong one such as `oklch(0.1 0.4 30)` works
- The text of an outlined button in the row under the pointer can be read well enough
- With reduced motion the menu on a phone appears at once
- The menus and dialogs of TinyMCE and of the JSON editor have the colours of the page
- The button that closes a dialog or a message shows the keyboard focus
- In the contrast themes of a system, the current entry of the menu, the current page and tab, the marked entry of a
  list and the chosen day of a calendar can be told, and the icons of the JSON editor can be seen. Open menus, dialogs
  and calendars have an edge
- The link around a picture and the search field of the JSON editor show the keyboard focus
- In a narrow window the page numbers of a list, long buttons of a form and the names of language and time zone in the
  top bar no longer run out of the card or the page. The names are hidden below 1024 px, and a title that is too long
  ends with "…"
- A `badge` of an own page has a colour with `bg-success`, `bg-info`, `bg-warning`, `bg-danger`, `text-bg-info` and
  `text-bg-warning` too. `text-bg-success` and `text-bg-danger`, which mark the rows of an import, were grey
- The search field and the menu of a line in the JSON editor can be read
- Undo and Redo of TinyMCE are pale while there is nothing to undo
- A `badge` of an own page with `text-white` on a background of your own is white
- The arrows that fold a JSON value in a list or on a detail page can be seen in the light scheme too, and show the
  keyboard focus

## 0.1.0 (2026-12-26)

The first version: starlette-admin 1.0.5 in Material Design 3, for Python 3.11 to 3.14.

- `BeerCssTheme` for `Admin(theme=...)`, with a navigation that folds, a drawer on phones, and a login page
- Light and dark, from the system or chosen by the user
- Colours from one accent, by name or as a CSS colour; corners and single tokens as options
- Every form field as an outlined text field, with Select2, flatpickr, TinyMCE and the JSON editor
- Material Symbols for starlette-admin and for own views
