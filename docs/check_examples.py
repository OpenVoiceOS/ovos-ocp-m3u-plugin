#!/usr/bin/env python3
"""Compare the tables and examples of the pages with the source files.

Standard library only. It reads the sources as text and never imports the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]

failures = []
compared = 0


def check(label, got, expected):
    global compared
    compared += 1
    if got != expected:
        failures.append(f"{label}: page has {got!r}, source has {expected!r}")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def table(page, header):
    """Rows of the table with this first header cell, without backticks."""
    rows, inside = [], False
    for line in read(page).splitlines():
        cells = [c.strip().replace("`", "") for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == header:
            inside = True
        elif inside and set(cells[0]) - set("-: "):
            rows.append(cells)
    if not rows:
        failures.append(f"{page}: no table with the header {header!r}")
    return rows


def strings(node):
    return [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]


def functions(path):
    return {n.name: n for n in ast.walk(ast.parse(read(path))) if isinstance(n, ast.FunctionDef)}


project = tomllib.loads(read("pyproject.toml"))["project"]
source = read("ovos_ocp_m3u_plugin/__init__.py")
code = functions("ovos_ocp_m3u_plugin/__init__.py")

# install line and dependency range
for page in PAGES:
    text = page.read_text(encoding="utf-8")
    for line in re.findall(r"^uv pip install (?!--python)(.+)$", text, re.M):
        check(f"{page.name} install", line.split()[-1], project["name"])
    for spec in re.findall(r"`(ovos-plugin-manager[<>=][^`]*)`", text):
        check(f"{page.name} dependency", spec, project["dependencies"][0])

# entry points and config value
declared = [[group, name, obj]
            for group, entries in project["entry-points"].items()
            for name, obj in entries.items()]
check("entry point table", table("docs/python.md", "Group"), declared)
config = ast.parse(read("ovos_ocp_m3u_plugin/config.py")).body[0].value
value = re.search(r"second entry point is `(.*)`", read("docs/python.md"))
check("config value", value and json.loads(value[1]), ast.literal_eval(config))
check("settings read by the plugin", source.count("self.settings"), 1)

# SEIs
seis = ast.literal_eval(next(n for n in ast.walk(code["supported_seis"]) if isinstance(n, ast.Return)).value)
row = next(r for r in table("docs/python.md", "Member") if r[0] == "supported_seis")
check("SEIs", row[1].split(": ")[1].split(", "), seis)

# address table against the substrings of validate_uri
substrings = strings(code["validate_uri"].body[-1])
for address, answer in table("docs/playlists.md", "Address"):
    check(f"address {address}", answer, "yes" if any(s in address for s in substrings) else "no")

# line table against the prefix in get_playlist_stream
calls = {n.func.attr: n.args[0].value for n in ast.walk(code["get_playlist_stream"])
         if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
         and n.args and isinstance(n.args[0], ast.Constant)}
check("split character", calls["split"], "\n")
for line, result in table("docs/playlists.md", "Playlist line"):
    check(f"line {line}", result, "returned" if line.startswith(calls["startswith"]) else "skipped")

# README example against the test
test = functions("test/test_extractor.py")["test_extract_stream_picks_first_http_line"]
body = next(n.value.value for n in ast.walk(test)
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Attribute)
            and n.targets[0].attr == "text")
asserted = next(n for n in ast.walk(test)
                if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "assertEqual")
readme = read("README.md")
block = re.search(r"```text\n(.*?)```", readme, re.S)
check("example playlist", block and block[1], body)
result = re.search(r"then returns `(.*?)`", readme)
check("example result", result and result[1], repr(ast.literal_eval(asserted.args[1])))

# Python examples against the entry point and the test
address = ast.literal_eval(asserted.args[0].args[0])
key = next(iter(ast.literal_eval(asserted.args[1])))
module, name = project["entry-points"]["opm.ocp.extractor"][project["name"]].split(":")
example = re.search(r"```python\n(.*?)```", readme, re.S)
check("README code", example and example[1],
      f"from {module} import {name}\n\n"
      f"extractor = {name}()\n"
      f'print(extractor.extract_stream("{address}"))\n')
# load_stream_extractors is in ovos_plugin_manager/ocp.py, outside this repository
quickstart = re.search(r"```python\n(.*?)```", read("docs/index.md"), re.S)
check("index.md code", quickstart and quickstart[1],
      "from ovos_plugin_manager.ocp import load_stream_extractors\n\n"
      "handler = load_stream_extractors()\n"
      f'meta = handler.extract_stream("{address}")\n'
      f'print(meta["{key}"])\n')

# member table against the signatures
members = [r[0] for r in table("docs/python.md", "Member")]
signatures = [f"{n}({ast.unparse(code[n].args).removeprefix('self, ')})"
              for n in ("validate_uri", "extract_stream")]
check("member table", members, ["supported_seis", *signatures])

for failure in failures:
    print(f"FAIL {failure}")
print(f"compared: {compared}, differences: {len(failures)}")
sys.exit(1 if failures else 0)
