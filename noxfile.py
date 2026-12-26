"""The version matrix. `uv run nox` runs the sessions that need no browser."""

import nox

nox.options.default_venv_backend = "uv"
nox.options.sessions = ["lint", "tests", "lowest"]

PYTHONS = ["3.11", "3.12", "3.13", "3.14"]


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
    session.run("pytest", "-m", "not e2e", *session.posargs)


@nox.session(python=PYTHONS[0])
def lowest(session: nox.Session) -> None:
    """The oldest versions that `pyproject.toml` allows."""
    install_package(session, "--resolution=lowest-direct")
    install_groups(session, "test")
    session.run("pytest", "-m", "not e2e", *session.posargs)


@nox.session
def lint(session: nox.Session) -> None:
    install_groups(session, "dev")
    session.run("ruff", "check", ".")
    session.run("ruff", "format", "--check", ".")
