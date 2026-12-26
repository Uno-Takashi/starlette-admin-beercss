import re
from pathlib import Path

import starlette_admin_beercss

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
