"""What this theme repeats of starlette-admin has to follow it. An update of starlette-admin shows up here first."""

import re
from pathlib import Path

import pytest
import starlette_admin
from class_coverage import KNOWN, literal_classes, uncovered
from starlette_admin.theme import CoreClasses, CoreIcons

import starlette_admin_beercss
from starlette_admin_beercss import BeerCssClasses, BeerCssIcons
from starlette_admin_beercss.icons import SYMBOLS

CORE = Path(starlette_admin.__file__).parent / "templates"
THEME = Path(starlette_admin_beercss.__file__).parent / "templates"


def blocks(file: Path) -> set[str]:
    return set(re.findall(r"\{%-? block (\w+)", file.read_text(encoding="utf-8")))


def test_every_core_icon_is_a_symbol():
    assert CoreIcons.icons.keys() - SYMBOLS.keys() == set()
    assert all(BeerCssIcons.icons[name].startswith("symbol ") for name in CoreIcons.icons)


def test_class_roles_are_core_vocabulary():
    assert BeerCssClasses.classes.keys() - CoreClasses.classes.keys() == set()


@pytest.mark.parametrize("template", ["base.html", "layout.html", "login.html", "error.html"])
def test_no_block_of_core_is_lost(template):
    """Applications fill these blocks, and an update of core may add new ones."""
    # What a template inherits is not lost: `base.html` extends the one of core, the others extend it.
    ours = blocks(THEME / template) | blocks(CORE / "base.html")
    if '"@core/' in (THEME / template).read_text(encoding="utf-8"):
        ours |= blocks(CORE / template)
    assert blocks(CORE / template) - ours == set()


def test_class_names_without_a_style():
    """`scripts/class_coverage.py` says what to do with a new one."""
    assert uncovered() == []


def test_the_list_of_known_names_is_not_out_of_date():
    assert KNOWN - literal_classes() == set()
