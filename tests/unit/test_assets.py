"""What frontend/build.mjs puts into the package."""

import json
import re
from pathlib import Path

import starlette_admin_beercss
from starlette_admin_beercss.icons import SYMBOLS

ROOT = Path(__file__).parents[2]
STATIC = Path(starlette_admin_beercss.__file__).parent / "static/starlette_admin_beercss"
STYLES = sorted(STATIC.rglob("*.css"))


def test_no_stylesheet_links_to_a_server():
    addresses = re.compile(r"url\(\s*[\"']?(?:https?:)?//")
    assert STYLES
    assert not [file.name for file in STYLES if addresses.search(file.read_text())]


def test_every_linked_file_exists():
    for file in STYLES:
        for address in re.findall(r"url\(\s*[\"']?(?!data:)([^\"')]+)", file.read_text()):
            assert (file.parent / address).is_file(), f"{file.name}: {address}"


def test_the_names_that_core_uses_are_free():
    """`.row` is a row of Bootstrap's grid in core, not one of Beer CSS."""
    css = (STATIC / "css/vendor/beercss.min.css").read_text()
    assert ".beer-row" in css
    assert not re.findall(r"\.(?:badge|page|row|tooltip)(?![\w-])", css)


def test_every_icon_is_in_the_stylesheet():
    names = set(re.findall(r"\.symbol-(\w+)\{--symbol:", (STATIC / "css/vendor/symbols.min.css").read_text()))
    assert set(SYMBOLS.values()) - names == set()
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert f"{len(names)} icons" in readme


def test_the_notices_name_the_versions():
    packages = json.loads((ROOT / "frontend/package.json").read_text(encoding="utf-8"))["devDependencies"]
    notices = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
    headings = set(re.findall(r"^## (.+)$", notices, re.M))
    names = {"beercss": "Beer CSS", "@material-symbols/svg-400": "Material Symbols", "tailwindcss": "Tailwind CSS"}
    assert headings == {f"{name} {packages[package]}" for package, name in names.items()}
