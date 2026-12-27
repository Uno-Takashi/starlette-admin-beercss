# starlette-admin-beercss

[![CI](https://github.com/Uno-Takashi/starlette-admin-beercss/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Uno-Takashi/starlette-admin-beercss/actions/workflows/ci.yml?query=branch%3Amain)
[![PyPI](https://img.shields.io/pypi/v/starlette-admin-beercss)](https://pypi.org/project/starlette-admin-beercss/)
[![Coverage](https://img.shields.io/endpoint?url=https://uno-takashi.github.io/starlette-admin-beercss/coverage/badge.json)](https://uno-takashi.github.io/starlette-admin-beercss/coverage/)

A theme for [starlette-admin](https://github.com/jowilf/starlette-admin), the admin of Starlette and FastAPI
applications, in Material Design 3. It is built on [Beer CSS](https://www.beercss.com).

**Works in Chrome, Firefox and Safari.** Every page, field and widget was looked at in the engines of all three.

![A list with a menu for each row](docs/images/list.png)

**[Look at the preview](https://uno-takashi.github.io/starlette-admin-beercss/)**: the example as static pages, in all languages,
light and dark. Saving and running actions need a server, so they do nothing there.

- **Nothing to rewrite.** Views, fields, actions and widgets stay as they are. The theme is one argument.
- **One colour is enough.** The light and the dark scheme are computed from it, and text on them is always readable.
- **Light and dark.** The page follows the system, and each user can choose. It has its colours before it is drawn.
- **4266 icons.** Material Symbols by name, also for your views. Font Awesome still works.
- **starlette-admin only.** No other Python dependency, no Node.js, and no style or font from another server.
- **Eight languages.** All those of starlette-admin: English, Chinese (simplified and traditional), French, German,
  Portuguese, Russian and Turkish.
- **Tested versions.** starlette-admin 1.0.5 on Python 3.11 to 3.15.

## Installation

```bash
pip install starlette-admin-beercss
```

Give the theme to the admin:

```python
from fastapi import FastAPI
from starlette_admin.contrib.sqla import Admin, ModelView

from starlette_admin_beercss import BeerCssTheme

app = FastAPI()
admin = Admin(engine, title="Bookshop", secret_key=SECRET_KEY, theme=BeerCssTheme())
admin.add_view(ModelView(Book, icon="symbol symbol-book"))
admin.mount_to(app)
```

That is all. The colours are options:

```python
theme = BeerCssTheme(accent="teal", base="slate", radius="0.5rem")
```

## What is in it

| | |
|---|---|
| **Look** | Material Design 3 on every page: lists, forms, details, dialogs, imports, the login and error pages |
| **Shell** | A navigation that folds, a drawer on phones, menus for the user, the language, the time zone and the colours |
| **Fields** | All fields of starlette-admin as outlined text fields, with Select2, flatpickr, TinyMCE and the JSON editor |
| **Dashboards** | All widgets of starlette-admin, such as figures, tables, tabs and charts |
| **Colours** | The 26 colours of Tailwind CSS by name, any CSS colour, or single tokens |

![A form with calendar in dark mode](docs/images/form-dark.png)

![A dashboard](docs/images/dashboard.png)

## Documentation

- [Installation](docs/installation.md): requirements, languages and own templates
- [Options](docs/options.md): colours, corners, icons, colour scheme
- [How it works](docs/stylesheets.md): the stylesheets and their order
- [Shared files](docs/shared-files.md): the two files that other themes use too
- [Limits](docs/limits.md): what looks different or is not included
- [Development](docs/development.md): the Dev Container, tests, a release
- [Changelog](CHANGELOG.md)

## Licence

MIT. Beer CSS, Material Symbols and the colour scales of Tailwind CSS are included; see
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). This project is not connected with Beer CSS, Google or
starlette-admin.
