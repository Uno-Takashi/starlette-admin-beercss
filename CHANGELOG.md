# Changelog

The versions follow [Semantic Versioning](https://semver.org/).

## Unreleased

### Changed

- The files of the theme are in a folder of their own, `static/starlette_admin_beercss/`. A `css/shell.css` in the
  `static_dir` of an application does not replace the theme's any more

### Fixed

- The menu for the colour scheme also works in browsers that refuse to store the choice. It then lasts until the next
  page
- The menu shows the colour scheme that was chosen in another window, and a page that the browser kept ("Back") is up
  to date again
- On a phone the menu closes with a click on a link, and takes the keyboard focus when it opens, also with animations
- A page on paper has no empty column for the menu, and a page with the dark scheme prints dark text on white
- Icons, switches, badges and filled buttons are printed, and icons, checkboxes and switches can be seen in the
  contrast themes of a system ("forced colours")

## 0.1.0 (2026-12-26)

The first version: starlette-admin 1.0.5 in Material Design 3, for Python 3.11 to 3.14.

- `BeerCssTheme` for `Admin(theme=...)`, with a navigation that folds, a drawer on phones, and a login page
- Light and dark, from the system or chosen by the user
- Colours from one accent, by name or as a CSS colour; corners and single tokens as options
- Every form field as an outlined text field, with Select2, flatpickr, TinyMCE and the JSON editor
- Material Symbols for starlette-admin and for own views
