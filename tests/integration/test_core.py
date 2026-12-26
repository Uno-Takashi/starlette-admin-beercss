"""What this theme repeats of starlette-admin has to follow it. An update of starlette-admin shows up here first."""

import re
from pathlib import Path

import pytest
import starlette_admin
from starlette_admin.theme import CoreIcons

import starlette_admin_beercss
from starlette_admin_beercss import BeerCssIcons
from starlette_admin_beercss.icons import SYMBOLS

CORE = Path(starlette_admin.__file__).parent / "templates"
THEME = Path(starlette_admin_beercss.__file__).parent / "templates"


def blocks(file: Path) -> set[str]:
    return set(re.findall(r"\{%-? block (\w+)", file.read_text(encoding="utf-8")))


def test_every_core_icon_is_a_symbol():
    assert CoreIcons.icons.keys() - SYMBOLS.keys() == set()
    assert all(BeerCssIcons.icons[name].startswith("symbol ") for name in CoreIcons.icons)


@pytest.mark.parametrize("template", ["base.html", "layout.html", "login.html", "error.html"])
def test_no_block_of_core_is_lost(template):
    """Applications fill these blocks, and an update of core may add new ones."""
    # What a template inherits is not lost: `base.html` extends the one of core, the others extend it.
    ours = blocks(THEME / template) | blocks(CORE / "base.html")
    if '"@core/' in (THEME / template).read_text(encoding="utf-8"):
        ours |= blocks(CORE / template)
    assert blocks(CORE / template) - ours == set()
