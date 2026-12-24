# AGENTS.md

`ovos-ocp-m3u-plugin` is an OCP stream extractor. It downloads a playlist and returns the first line that starts with `http`.

## Map

| Path | Holds |
|---|---|
| `ovos_ocp_m3u_plugin/__init__.py` | `OCPPlaylistExtractor`, the full plugin |
| `ovos_ocp_m3u_plugin/config.py` | The value of the config entry point |
| `ovos_ocp_m3u_plugin/version.py` | The version. The release workflow writes it |
| `pyproject.toml` | Metadata, dependency range, two entry points |
| `test/test_extractor.py` | Unit tests. They mock `requests.get` |
| `docs/` | Documentation. Start at `docs/index.md` |
| `docs/check_examples.py` | Compares the pages with the code |
| `.github/workflows/` | Calls to the reusable workflows of `OpenVoiceOS/gh-automations` |

The base class and the caller, `StreamHandler`, are in `ovos-plugin-manager`
(`ovos_plugin_manager/templates/ocp.py` and `ovos_plugin_manager/ocp.py`).

## Commands

Tests. `.github/workflows/build-tests.yml` installs the extra `test` and runs `pytest test -v`:

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/pytest test -v
```

Lint, as `.github/workflows/lint.yml` runs it. The result does not block a merge:

```bash
uvx ruff@0.15.22 check . --exclude _gh_automations
```

Documentation check:

```bash
python3 docs/check_examples.py
```

## What the workflows and the tests check

- `opm-check.yml` fails when the package does not build or install.
  It reports the import results and what `ovos-plugin-manager` finds.
  A wrong entry point name does not fail it, so check the name in `pyproject.toml`.
- `repo-health.yml` reports a version block that is missing from `version.py`.
  The report does not fail the check.
- `release_workflow.yml`: a merged pull request into `dev` publishes an alpha release.
  A pull request that changes only documentation publishes none, for example `README.md` or `docs/*.md`.
  A pull request that `allcontributors` or `pre-commit-ci` opens publishes none.
  The workflow writes `version.py`, so do not edit it.
- `test/test_extractor.py`: `m3u` and `pls` are in `supported_seis`.
  A playlist with no `http` line gives the input address back.
