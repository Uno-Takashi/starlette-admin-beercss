"""Pictures of the example in light and dark mode, on a wide window and on a phone, and a check with axe.

    uv run python scripts/screenshot.py OUT [--only list,edit] [--browser webkit] [--axe] [--theme core]

It fails when a script fails, a state cannot be reached or a page is wider than its window. `--axe` also fails when more
elements break a rule here than in the same state of starlette-admin's own theme. `--theme core` takes pictures of that
theme. ACCENT, BASE and RADIUS in the environment set the options of this one.
"""

import argparse
import sys
import threading
import time
from collections.abc import Iterator
from concurrent.futures import ProcessPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

import uvicorn
from playwright.sync_api import Browser, ConsoleMessage, Page, sync_playwright

sys.path.insert(0, str(Path(__file__).parent.parent / "example"))
from states import STATES, log_in, open_state

VARIANTS = ["light", "dark", "light-phone", "dark-phone"]
THEMES = ["beercss", "core"]
BROWSERS = ["chromium", "firefox", "webkit"]
# More than this, and pages time out.
WORKERS = 4

Job = tuple[str, str]  # state, variant
Violations = dict[str, list[str]]  # rule -> elements


@dataclass
class Result:
    violations: dict[str, Violations] = field(default_factory=dict)  # by state
    problems: list[str] = field(default_factory=list)

    def add(self, other: "Result") -> None:
        self.violations |= other.violations
        self.problems += other.problems


def build_app(theme: str):
    from app import build_app
    from starlette_admin.theme import DefaultTheme

    return build_app(DefaultTheme() if theme == "core" else None)


@contextmanager
def running_example(theme: str = "beercss") -> Iterator[str]:
    """A server with data of its own. Gives its address."""
    server = uvicorn.Server(uvicorn.Config(build_app(theme), port=0, log_level="warning"))
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    while not server.started:
        time.sleep(0.02)
    yield f"http://127.0.0.1:{server.servers[0].sockets[0].getsockname()[1]}"
    server.should_exit = True
    thread.join()


def new_page(browser: Browser, variant: str) -> Page:
    scheme, _, device = variant.partition("-")
    page = browser.new_context(
        color_scheme=scheme,
        viewport={"width": 390 if device else 1280, "height": 800},
        device_scale_factor=2 if device else 1,
        reduced_motion="reduce",
    ).new_page()
    page.set_default_timeout(10000)
    return page


def set_core_scheme(page: Page, variant: str) -> None:
    """Core's theme does not follow the system."""
    scheme = variant.partition("-")[0]
    page.add_init_script(
        "document.addEventListener('readystatechange', () => "
        f"document.documentElement.setAttribute('data-bs-theme', '{scheme}'))"
    )


def violations(page: Page) -> Violations:
    from axe_playwright_python.sync_playwright import Axe

    found = Axe().run(page).response["violations"]
    return {rule["id"]: [node["html"] for node in rule["nodes"]] for rule in found}


def watch(page: Page, problems: list[str]) -> None:
    def on_console(message: ConsoleMessage) -> None:
        # Some states are pages that answer with an error.
        if message.type == "error" and "responded with a status of 4" not in message.text:
            problems.append(f"{page.url}: {message.text}")

    page.on("console", on_console)
    page.on("pageerror", lambda error: problems.append(f"{page.url}: {error}"))


def run_variant(browser: Browser, base: str, variant: str, names: list[str], options: argparse.Namespace) -> Result:
    result = Result()
    # The states of the login page come before the login.
    names = sorted(names, key=lambda name: not STATES[name].path.startswith("login"))
    page = new_page(browser, variant)
    watch(page, result.problems)
    if options.theme == "core":
        set_core_scheme(page, variant)
    logged_in = False
    for name in names:
        state = STATES[name]
        if not logged_in and not state.path.startswith("login"):
            log_in(page, base)
            logged_in = True
        try:
            open_state(page, base, state)
        except Exception as error:
            result.problems.append(f"{name}-{variant}: {str(error).splitlines()[0]}")
        if page.evaluate("document.documentElement.scrollWidth > innerWidth"):
            result.problems.append(f"{name}-{variant}: wider than the window")
        page.screenshot(path=options.out / f"{name}-{variant}.png", full_page=state.whole_page)
        if options.axe:
            result.violations[f"{name}-{variant}"] = violations(page)
    page.context.close()
    return result


def run_jobs(jobs: list[Job], options: argparse.Namespace) -> Result:
    result = Result()
    with running_example(options.theme) as base, sync_playwright() as playwright:
        browser = playwright[options.browser].launch()
        for variant in dict.fromkeys(variant for _, variant in jobs):
            names = [name for name, other in jobs if other == variant]
            result.add(run_variant(browser, base, variant, names, options))
        browser.close()
    return result


def choose_jobs(only: list[str]) -> list[Job]:
    """What changes the data comes last."""
    return sorted(
        (
            (name, variant)
            for name, state in STATES.items()
            for variant in VARIANTS
            if (not only or name in only) and (state.on_phone or "phone" not in variant)
        ),
        key=lambda job: STATES[job[0]].changes_data,
    )


def take(options: argparse.Namespace) -> Result:
    options.out.mkdir(parents=True, exist_ok=True)
    jobs = choose_jobs(options.only)
    parts = [part for part in (jobs[number::WORKERS] for number in range(WORKERS)) if part]
    result = Result()
    with ProcessPoolExecutor(WORKERS) as pool:
        for part in [pool.submit(run_jobs, part, options) for part in parts]:
            result.add(part.result())
    for problem in dict.fromkeys(result.problems):
        print(f"PROBLEM {options.theme}: {problem}")
    return result


def count(found: Violations, rule: str) -> int:
    return len(found.get(rule, []))


def compare(ours: dict[str, Violations], core: dict[str, Violations]) -> bool:
    """Whether no rule is broken by more elements here than in the same state of core's theme."""
    rules = {rule for found in ours.values() for rule in found}
    print(f"axe: {len(ours)} pictures, {len(rules)} rules broken: {', '.join(sorted(rules))}")
    worse = [
        (state, rule)
        for state, found in ours.items()
        for rule in found
        if count(found, rule) > count(core[state], rule)
    ]
    for state, rule in worse:
        print(f"- {state}: {rule}, {count(ours[state], rule)} elements, in core {count(core[state], rule)}")
        for node in dict.fromkeys(ours[state][rule][:4]):
            print(f"    {node[:200]}")
    print(f"axe: {len(worse)} differences from core")
    return not worse


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.partition("\n")[0])
    parser.add_argument("out", type=Path)
    parser.add_argument("--only", type=lambda text: text.split(","), default=[], help="names of states")
    parser.add_argument("--browser", choices=BROWSERS, default="chromium")
    parser.add_argument("--theme", choices=THEMES, default="beercss")
    parser.add_argument("--axe", action="store_true")
    options = parser.parse_args()
    ours = take(options)
    passed = not ours.problems
    if options.axe and options.theme != "core":
        core = take(argparse.Namespace(**vars(options) | {"theme": "core", "out": options.out / "core"}))
        passed = compare(ours.violations, core.violations) and passed
    sys.exit(not passed)


if __name__ == "__main__":
    main()
