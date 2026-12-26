---
name: maintenance
description: Periodic maintenance of starlette-admin-beercss. Fixes known vulnerabilities first, then updates the Dev Container, the GitHub Actions (pinned to commit SHAs), the Python tools and the vendored assets (Beer CSS, Material Symbols), repairs what an update breaks, looks for new versions of starlette-admin and Python, and merges small pull requests once CI is green. Asks whether to publish a patch release afterwards. Use when asked for "maintenance", "update the dependencies", "security patches", "upgrade", or when called by bulk-maintenance.
metadata:
  internal: "true"
---

# maintenance: security fixes, dependencies, new versions of starlette-admin and Python

Read `docs/development.md` and `.specify/memory/constitution.md` first; their rules apply here.

- Everything runs in the Dev Container. Notes and logs go to `.maintenance/` (git-ignored).
- `<D>` is today's date (`date +%F`), used in branch names.
- **Ask** only where this file says **ask** (`AskUserQuestion`; as a subagent of bulk-maintenance, stop there and return
  the question as "waiting for the user"). Decide everything else and explain it in the pull request.
- One small pull request per section, from a fresh `origin/main`. Never push to `main`.
- **Merging**: `gh pr merge --merge` once CI has run and every check is green. An empty list of checks is not green.
- Only versions that were published at least a day ago, like the `cooldown` of Dependabot.
- CI stays on Linux. While the repository is private, its minutes are limited: Firefox and WebKit run in the Dev Container.

## 1. Prepare

1. `git status` is clean on `main`, then `git pull --ff-only`. If it is not clean, **ask** and leave it alone.
2. `mkdir -p .maintenance`, and write the present versions to `.maintenance/before.md`: `uv tree --outdated --depth 1
   --all-groups`, `npm --prefix frontend outdated`, `.devcontainer/devcontainer-lock.json`, every `uses:` in
   `.github/workflows/`.
3. `gh pr list --state open`. Take a pull request of Dependabot in its section below: merge it when CI is green, or close it
   with "included in #N" when yours replaces it. Leave those of people alone.

## 2. Security (`fix/security-<D>`)

```bash
uv export -q --frozen --no-hashes --no-emit-project --all-groups --format requirements-txt > .maintenance/req.txt
uvx pip-audit -r .maintenance/req.txt
npm --prefix frontend audit
gh api repos/{owner}/{repo}/dependabot/alerts --jq '.[] | select(.state=="open") | [.security_advisory.severity, .dependency.package.name] | @tsv'
```

The last one fails while the alerts of the repository are off; say so in the report.

Upgrade what has a fix (`uv lock --upgrade-package NAME`, or the version in `frontend/package.json`), run §6 and merge this
before anything else. Judge by where the code runs: Beer CSS is shipped to browsers, Python tools and the other npm packages
only run here. **A problem in a shipped file calls for a release (§8).** Report what has no fix yet.

## 3. Dev Container and CI (`ci/maintenance-<D>`)

1. `npx --yes @devcontainers/cli upgrade --workspace-folder .` updates the lock file. For a new major version of a feature,
   or a newer image, read the release notes, use a pull request of its own, and merge it only after `devcontainer build
   --workspace-folder <checkout>` has passed on the host.
2. Actions are pinned to commits, with the version as a comment. For each `uses:` take the newest release (`gh api
   repos/OWNER/ACTION/releases/latest --jq .tag_name`) and its commit (`gh api repos/OWNER/ACTION/commits/TAG --jq .sha`), and
   change it in both workflows. Read the notes for renamed inputs.
3. gitleaks is an image with a fixed version and digest in `ci.yml`, which Dependabot does not see: compare it with `gh api
   repos/gitleaks/gitleaks/releases/latest --jq .tag_name`, and change `docs/development.md` with it. If it finds a real key,
   stop and **ask**: the key has to be revoked before anything else.
4. `uvx --from actionlint-py actionlint .github/workflows/*.yml && uvx zizmor --offline .github/workflows`

`release.yml` runs only for a release. After a change to it, rehearse it on `main` with
`gh workflow run release.yml -f bump=patch -f target=nowhere`, which publishes nothing. It needs an entry `## Unreleased` in
`CHANGELOG.md`.

## 4. Python tools (`build/python-<D>`)

`uv lock --upgrade && uv sync --frozen`. After an update of Playwright, install its browsers again: `uv run playwright install
--with-deps --only-shell chromium firefox webkit`. A newer Ruff may format differently; keep that in a commit of its own.

## 5. Assets (`build/assets-<D>`)

These versions are exact in `frontend/package.json`, and the built files are committed.

| Package | What it does here |
|---|---|
| `beercss` | The look, and the font of the icons. `frontend/build.mjs` stops when an address of another server is left |
| `@material-symbols/svg-400` | The few icons that the stylesheet uses as pictures |
| `fontkit` | Reads the names of the icons from the font |
| `tailwindcss` | Only the colour scales |
| `esbuild` | Joins the stylesheets |

1. Change the version, `npm --prefix frontend install`, `npm --prefix frontend run build`. The build also renews
   `THIRD_PARTY_NOTICES.md`.
2. Beer CSS gets a pull request of its own. Read its changelog, take pictures before and after with `scripts/screenshot.py`
   and **look at them**, light and dark. If the look changes, the pictures go into the pull request with `gh pr-artifact
   publish`. A clear change of the look: **ask**.
3. `git grep -n "OLD VERSION"` finds where the documents name it.
4. An icon that disappears breaks applications that use its name. Compare the names in `symbols.min.css`, and list missing ones
   in `CHANGELOG.md`.

## 6. Checks

Fix the cause until all pass. The browsers use four processes, so run one browser at a time:

```bash
uv run ruff check . && uv run ruff format --check .
npm --prefix frontend run check
uv run pytest -m "not e2e"
uv run nox -s tests lowest package
uv run nox -s e2e
```

## 7. New versions of starlette-admin and Python (`feat/starlette-admin-X.Y`, `feat/python-X.Y`)

- **A new starlette-admin**: follow "A new version of starlette-admin" in `docs/development.md`. The upper limit in
  `pyproject.toml` rises only after every picture was looked at. A change of the shared stylesheets goes into
  `docs/shared-files.md`.
- **A new Python**, once starlette-admin supports it.
- The versions are in `noxfile.py`, `.github/workflows/ci.yml`, the classifiers in `pyproject.toml`, `README.md` and `docs/`.
- **Dropping** a version takes it away from users: **ask**.

## 8. Release (ask)

Did something that users install change (a shipped file, a fix, a new version of starlette-admin or Python)? Then **ask**
"Publish X.Y.Z with these updates?", and on a yes follow [the release skill](../release/SKILL.md). Updates of tools need no
release.

## 9. Report and clean up

```markdown
## maintenance <D>
- Security: fixed <packages / none>; left <package, severity, where it runs, why / none>
- Merged: #N title …
- Left open: #N title, reason
- Versions: Beer CSS <a> → <b> · icons · starlette-admin and Python · Actions (majors)
- Visible changes: <what, with pictures / none>
- Release: <X.Y.Z / no, why>
- Checks: ruff · assets · tests · Chromium, Firefox, WebKit · lowest · package · CI (name what failed or was skipped)
- For you to do: …
```

Go back to `main`, delete merged local branches and `artifacts/`, and keep `.maintenance/`.
