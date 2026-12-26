# Feature Specification: Beer CSS theme for starlette-admin

**Created**: 2026-12-26 | **Status**: Accepted

starlette-admin draws its pages for Tabler. This package gives them the look of Material Design 3 with Beer CSS.

## User Scenarios

### 1. The new look without other changes (P1)

A developer passes `theme=BeerCssTheme()` to `Admin`, and every page has the new look.

1. **Given** views with any field of core, **When** list, detail, create and edit pages open, **Then** they are complete
   and readable, and everything that opens (menus, dialogs, calendars, select boxes) works.
2. **Given** a dashboard with widgets of core, **When** it opens, **Then** cards, charts, tabs and panels fit the theme.
3. **Given** a phone, **When** a page opens, **Then** the navigation is behind a button and the page does not scroll
   sideways.

### 2. Light and dark (P1)

1. **Given** a system in dark mode, **When** a page opens, **Then** it is dark from the first paint.
2. **Given** a choice in the menu, **When** other pages open, **Then** they have the same mode.

### 3. Own colours (P2)

1. **Given** one accent colour, **When** a page opens, **Then** the light and the dark scheme follow from it and all
   text is readable.
2. **Given** a value that is no colour, **When** the theme is created, **Then** it says so in an error.

### 4. Icons (P2)

1. **Given** a view with `icon="symbol symbol-book"`, **When** the menu shows, **Then** it has that Material Symbol.
2. **Given** a view that names an icon of Font Awesome, **When** the menu shows, **Then** it still has that icon.

## Success Criteria

- Every page, widget and field template of starlette-admin 1.0.5 was looked at in light and dark mode in Chromium,
  Firefox and WebKit.
- axe reports nothing that it does not also report for core's own theme.
- The wheel works in an empty project.

## Out of Scope

Own components for dashboards, right-to-left languages (core has none), pages of plugins.
