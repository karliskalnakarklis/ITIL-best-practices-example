# versiondemo

[![CI](https://github.com/karliskalnakarklis/ITIL-best-practices-example/actions/workflows/ci.yml/badge.svg)](https://github.com/karliskalnakarklis/ITIL-best-practices-example/actions/workflows/ci.yml)

A tiny command line tool that converts Celsius to Fahrenheit. The program is
deliberately small. Its purpose is to demonstrate **ITIL best practices in a
practical software maintenance workflow**: versioned changes, automated quality
checks, and a controlled release of system updates.

## What it does

```bash
versiondemo 100
# 100.0 C = 212.0 F

versiondemo --version
# versiondemo 1.0.0
```

## Run it locally

```bash
pip install -e ".[test]"
pytest -v
versiondemo 37
```

## How the ITIL workflow is implemented

| ITIL idea | Where to see it |
|-----------|-----------------|
| **Versioning of every change** | Semantic version in [`src/versiondemo/__init__.py`](src/versiondemo/__init__.py), recorded in [`CHANGELOG.md`](CHANGELOG.md), and matched by a git tag. |
| **Service quality and stability** | The [CI workflow](.github/workflows/ci.yml) runs the tests on every push and pull request. A red build blocks the change. |
| **Controlled delivery of updates** | The [release workflow](.github/workflows/release.yml) only runs on a version tag, builds a wheel, then waits for manual approval on the protected `production` environment before publishing the release. |

## How to release a new version

1. Update `__version__` in `src/versiondemo/__init__.py` and add an entry to `CHANGELOG.md`.
2. Commit and push to `main`. CI runs the tests.
3. Tag the release and push the tag:
   ```bash
   git tag v1.0.0
   git push origin v1.0.0
   ```
4. The release workflow builds the wheel and pauses for approval.
5. Approve the `production` deployment. The GitHub Release is published with the wheel attached.

See the [Releases page](https://github.com/karliskalnakarklis/ITIL-best-practices-example/releases) for published versions.
