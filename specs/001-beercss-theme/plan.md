# Implementation Plan: Beer CSS theme for starlette-admin

**Spec**: [spec.md](./spec.md) | **Contract**: [public-api.md](./contracts/public-api.md)

## Technical Context

Python 3.11 to 3.15; starlette-admin 1.0.5 and later versions below 2; Beer CSS 5 with the font Material Symbols, built with
esbuild. Tests with pytest; Playwright and axe for the browsers.

## Decisions

| Decision | Reason |
|---|---|
| Own shell and login page, all other templates from core | One place per page to maintain |
| Tabler's stylesheet is not loaded, its script is | The script only needs a few class names. Recoloured Tabler still looks like Tabler |
| `tabler-compat.css` and `widgets-compat.css` from starlette-admin-oat | The same markup, the same rules. Only the tokens differ |
| Cascade layers: `beercss.settings`, `beercss.adapt`, `beercss.rest`, `theme`, `compat`, `admin` | The order decides, not the weight of selectors. The stylesheet of an application is in no layer and wins |
| Beer CSS is built from its sources | Its published file loads fonts from another server, and its reset has to be corrected before its elements |
| `badge`, `page`, `row` and `tooltip` of Beer CSS get the prefix `beer-` in the build | Core uses the same names for something else. The other shared names do not disturb each other |
| Every Material Symbol is a class that writes the name with `::before` | Core draws icons as empty `<i class="...">`. The names are read from the font |
| Colour schemes are computed in Python from one colour | Readable text for every accent, no script, no flash of other colours |

## Structure

```text
src/starlette_admin_beercss/
  theme.py  classes.py  icons.py       # what `Admin(theme=...)` uses
  domain/                              # colours in plain Python
  templates/                           # shell, menu, login
  static/starlette_admin_beercss/      # tokens, compat (2 shared files), theme
    css/vendor/, fonts/                # built by frontend/
frontend/                              # the build (Node.js, development only)
example/                               # every page, field and widget of core
scripts/                               # pictures, preview, class names without a style, release
tests/                                 # pages without a browser; tests/e2e with one
```

`domain` imports neither Starlette nor starlette-admin.
