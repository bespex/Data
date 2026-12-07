#!/usr/bin/env python3
"""Validate every dataset in this repository.

Convention (see CLAUDE.md):

    <dataset>/v<N>/<name>.json            the data
    <dataset>/v<N>/<name>.schema.json     its JSON schema (required)
    <dataset>/v<N>/<name>.check.py        optional extra rules: def check(data) -> list[str]

Every `*.schema.json` is paired with the sibling file without `.schema`. The data's top-level
"schema" must equal N of the folder name. A data file without a schema is an error.

Usage: python3 scripts/validate.py        (needs the `jsonschema` package)
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

root = Path(__file__).resolve().parent.parent
errors: list[str] = []
count = 0

for data_path in sorted(root.glob("*/v*/*.json")):
    if data_path.name.endswith(".schema.json"):
        continue
    rel = data_path.relative_to(root)
    m = re.fullmatch(r"v(\d+)", data_path.parent.name)
    if not m:
        errors.append(f"{rel}: folder must be named v<N>")
        continue
    schema_path = data_path.with_name(data_path.stem + ".schema.json")
    if not schema_path.exists():
        errors.append(f"{rel}: no schema ({schema_path.name} missing)")
        continue
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        errors.append(f"{rel}: invalid JSON: {e}")
        continue
    count += 1
    for e in Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data):
        errors.append(f"{rel}: {'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}")
    if isinstance(data, dict) and data.get("schema") != int(m.group(1)):
        errors.append(f"{rel}: top-level \"schema\" must be {m.group(1)} to match the folder")
    check_path = data_path.with_name(data_path.stem + ".check.py")
    if check_path.exists():
        spec = importlib.util.spec_from_file_location(f"check_{count}", check_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        errors.extend(f"{rel}: {msg}" for msg in mod.check(data))

for schema_path in sorted(root.glob("*/v*/*.schema.json")):
    if not schema_path.with_name(schema_path.name.replace(".schema.json", ".json")).exists():
        errors.append(f"{schema_path.relative_to(root)}: schema without data file")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"ok: {count} data files")
