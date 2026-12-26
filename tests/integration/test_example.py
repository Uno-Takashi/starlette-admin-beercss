"""The example has every template of core, so the pictures and the browser tests see all of them."""

from pathlib import Path

import jinja2
import pytest
import starlette_admin
from app import build_app
from starlette.testclient import TestClient

TEMPLATES = Path(starlette_admin.__file__).parent / "templates"
FORMS = ("create", "edit?pk=1", "detail?pk=1")
PAGES = [
    "",
    "widgets",
    *(f"{key}/list" for key in ("book", "author", "tag", "sample")),
    *(f"{key}/{page}" for key in ("book", "author", "sample") for page in FORMS),
    "_api/book/inline-edit?pk=1&field=title",
    "missing",
]


@pytest.fixture
def rendered(monkeypatch: pytest.MonkeyPatch) -> set[str]:
    """The names of the templates of core that were read."""
    names: set[str] = set()
    get_source = jinja2.PackageLoader.get_source

    def record(self, environment, template):
        source = get_source(self, environment, template)
        names.add(template)
        return source

    monkeypatch.setattr(jinja2.PackageLoader, "get_source", record)
    return names


@pytest.fixture
def client(rendered: set[str]) -> TestClient:
    client = TestClient(build_app(), base_url="http://localhost/admin/")
    client.get("login")
    headers = {"X-CSRFToken": client.cookies["starlette_admin_csrftoken"]}
    client.post("login", data={"username": "admin", "password": "admin"}, headers=headers)
    return client


def test_every_template_of_core_is_in_the_example(client: TestClient, rendered: set[str]) -> None:
    for page in PAGES:
        assert client.get(page).status_code == (404 if page == "missing" else 200), page
    every = {path.relative_to(TEMPLATES).as_posix() for path in TEMPLATES.rglob("*.html")}
    assert every - rendered == set()
