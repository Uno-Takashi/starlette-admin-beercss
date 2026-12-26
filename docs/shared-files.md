# Shared files

`tabler-compat.css` and `widgets-compat.css` know nothing of Beer CSS. They read only variables that start with
`--tblr-`, and `tokens.css` is the only file that gives these a value. Tests keep this up: no other variable may be read,
every one that is read without a fallback has a value, and no colour is written down.

The same two files are in [starlette-admin-oat](https://github.com/Uno-Takashi/starlette-admin-oat) and
[starlette-admin-basecoat](https://github.com/Uno-Takashi/starlette-admin-basecoat), so a change of one belongs into all of them.

## What a theme has to bring along

This is what the files expect from the library below them, and Beer CSS does not have:

| Expected | Where it is here |
|---|---|
| `button` and `input` without a style of the library | `all: revert` in `tokens.css` |
| `box-sizing: border-box` on every element, also after `revert` | `tokens.css` |
| Tables with collapsed borders, or `.table-bordered` has double lines | `parts.css` |
| `[hidden]` wins over `display` | `tokens.css` |
| `compat-utilities` between `compat` and `admin`, in a theme that declares the order of its layers | `frontend/src/beercss.css` |
| `--tblr-*` colours that a script can read as `rgb()`, for ApexCharts | `@property` in `tokens.css` |
