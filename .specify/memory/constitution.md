# starlette-admin-beercss Constitution

## Core Principles

### I. Core's Pages Stay Core's Pages

The theme replaces the shell, the menu and the login page. Every other template is the one of starlette-admin, so that
an update of core arrives without a copy to maintain. A template of core is only replaced where CSS cannot do it, and
the reason is written down in `specs/`. The names of core's blocks stay.

### II. Two Kinds of Styles

`tabler-compat.css` and `widgets-compat.css` style the markup of core and of its widgets. They read no tokens but
`--tblr-*` and know nothing of Beer CSS, because other themes use the same files. What belongs to Material Design is
in files of its own. Every change of a shared file is noted in `docs/shared-files.md`.

### III. Beer CSS First

Colours, shapes and components come from Beer CSS and its tokens, so that colour schemes and dark mode keep working.
Own CSS is only written for what Beer CSS does not have and for markup that the theme cannot change.

### IV. Proven, Not Claimed

A page, a browser or a Python version is supported while a test or a checked picture covers it. Limits are listed in
`docs/limits.md`.

### V. Nothing From Other Servers

The theme loads its styles, scripts and fonts from the package. Values that options put into a page are checked first,
so that they cannot close an element.

## Technology Constraints

- Runtime dependency: starlette-admin only. Node.js is a development tool; built files ship inside the wheel.
- Third-party assets have pinned versions, and their licences are in `THIRD_PARTY_NOTICES.md`.

## Development Workflow

- Work happens in the Dev Container. Specifications live in `specs/` (Spec Kit).
- Every change is a small pull request with one topic. If it changes the look, pictures belong to it.
- Gates: `ruff check`, `ruff format --check`, `pytest`, the check of the built files, and the browser tests.

## Governance

This constitution takes precedence over other conventions in the repository. Amendments are made in this file with a
version bump (major: a principle is removed or redefined; minor: one is added; patch: wording).

**Version**: 1.0.0 | **Ratified**: 2026-12-26 | **Last Amended**: 2026-12-26
