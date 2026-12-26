"""The version matrix. `uv run nox` runs the sessions that need no browser."""

import os
import shutil
from pathlib import Path

import nox

nox.options.default_venv_backend = "uv"
nox.options.sessions = ["lint", "tests", "lowest", "package"]

PYTHONS = ["3.11", "3.12", "3.13", "3.14"]
# Without Playwright, those of the browser cannot even be collected.
WITHOUT_BROWSER = "--ignore=tests/e2e"


def install_package(session: nox.Session, *arguments: str) -> None:
    """The built package. It is always built again, because uv does not notice changes in the sources."""
    session.install("--reinstall-package", "starlette-admin-beercss", *arguments, ".")


def install_groups(session: nox.Session, *groups: str) -> None:
    session.install(*nox.project.dependency_groups(nox.project.load_toml("pyproject.toml"), *groups))


@nox.session(python=PYTHONS)
def tests(session: nox.Session) -> None:
    """Everything without a browser, against the built package."""
    install_package(session)
    install_groups(session, "test")
    session.run("pytest", WITHOUT_BROWSER, *session.posargs)


@nox.session(python=PYTHONS[0])
def lowest(session: nox.Session) -> None:
    """The oldest versions that `pyproject.toml` allows."""
    install_package(session, "--resolution=lowest-direct")
    install_groups(session, "test")
    session.run("pytest", WITHOUT_BROWSER, *session.posargs)


@nox.session
def lint(session: nox.Session) -> None:
    install_groups(session, "dev")
    session.run("ruff", "check", ".")
    session.run("ruff", "format", "--check", ".")


@nox.session
def package(session: nox.Session) -> None:
    """The wheel with nothing but starlette-admin.

    Argument: a wheel that is already built.
    """
    folder = Path(session.create_tmp()) / "dist"
    shutil.rmtree(folder, ignore_errors=True)
    if session.posargs:
        [wheel] = session.posargs
    else:
        session.run("uv", "build", "--quiet", "--out-dir", str(folder), external=True)
        [wheel] = map(str, folder.glob("*.whl"))
    session.install(wheel)
    session.run("python", "scripts/check_package.py")


@nox.session
@nox.parametrize("browser", ["chromium", "firefox", "webkit"])
def e2e(session: nox.Session, browser: str) -> None:
    """The browser tests, and every state in light and dark mode compared with core's theme."""
    install_package(session)
    install_groups(session, "test", "e2e")
    session.run("playwright", "install", *(["--with-deps"] if "CI" in os.environ else []), "--only-shell", browser)
    session.run("pytest", "tests/e2e", "--dist", "load", *session.posargs, env={"E2E_BROWSER": browser})
    session.run("python", "scripts/screenshot.py", f"artifacts/{browser}", "--axe", "--browser", browser)
