from collections.abc import Callable

import pytest
from app import build_app
from starlette.testclient import TestClient

from starlette_admin_beercss import BeerCssTheme


@pytest.fixture(scope="session")
def sign_in() -> Callable[..., TestClient]:
    """`sign_in(BeerCssTheme(...))` starts the example with this theme and returns a client for the user "admin"."""

    def sign_in(theme: BeerCssTheme | None = None) -> TestClient:
        client = TestClient(build_app(theme))
        client.get("/admin/login")
        client.headers["X-CSRFToken"] = client.cookies["starlette_admin_csrftoken"]
        client.post("/admin/login", data={"username": "admin", "password": "admin"}).raise_for_status()
        return client

    return sign_in


@pytest.fixture(scope="module")
def client(sign_in) -> TestClient:
    return sign_in()
