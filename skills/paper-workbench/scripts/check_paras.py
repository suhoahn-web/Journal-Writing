#!/usr/bin/env python3
"""Check a folder of workbench paragraph files (<id>.json) before they are written to the database.

Usage: python3 check_paras.py FOLDER
Exit status 1 if anything must be fixed.
"""
import json
import re
import sys
from pathlib import Path

TYPES = {"title", "h", "p", "eq", "tab", "fig"}
FITS = {"follow", "adapt", "own"}
MATH = re.compile(r"(?<!\\)\$(?:[^$\\]|\\.)+\$")
NUMBER = re.compile(r"\d+(?:,\d{3})+(?:\.\d+)?|\d+(?:\.\d+)?")


def numbers(sentence):
    return sorted(n.replace(",", "") for n in NUMBER.findall(MATH.sub(" ", sentence)))


def check(name, p):
    errors, warnings = [], []
    if not re.fullmatch(r"[A-Za-z0-9-]+", name):
        errors.append("id may hold only letters, digits and hyphens")
    if p.get("type") not in TYPES:
        errors.append(f"unknown type {p.get('type')!r}")
    if not isinstance(p.get("o"), (int, float)):
        errors.append("o (order) is missing")
    if not p.get("sec"):
        errors.append("sec is missing")
    if p.get("type") == "eq":
        if not p.get("tex"):
            errors.append("tex is missing")
        return errors, warnings
    en, ko = p.get("en") or [], p.get("ko") or []
    if not en or len(en) != len(ko):
        errors.append(f"{len(en)} English and {len(ko)} Korean sentences")
    for i, (a, b) in enumerate(zip(en, ko), 1):
        if sorted(MATH.findall(a)) != sorted(MATH.findall(b)):
            errors.append(f"sentence {i}: mathematics differs")
        if numbers(a) != numbers(b):
            warnings.append(f"sentence {i}: numbers differ, English {numbers(a)}, Korean {numbers(b)}")
        if re.search(r"\\(cite|ref|text|emph)", a + b):
            errors.append(f"sentence {i}: LaTeX command left in the text")
    if p["type"] != "h" and not p.get("label"):
        errors.append("label is missing")
    if p.get("fit") and p["fit"] not in FITS:
        errors.append(f"unknown fit {p['fit']!r}")
    if p.get("fit") == "own" and p.get("key"):
        errors.append("fit is own but a key-paper paragraph is given")
    if p.get("us") and p["type"] == "p" and len(p["us"].get("s", [])) != len(en):
        errors.append(f"{len(p['us'].get('s', []))} summaries for our {len(en)} sentences")
    if p["type"] == "p" and not p.get("us"):
        warnings.append("no key-paper comparison yet")
    return errors, warnings


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    files = sorted(Path(sys.argv[1]).glob("*.json"))
    if not files:
        sys.exit("no .json files in that folder")
    failed, order = 0, {}
    for f in files:
        p = json.loads(f.read_text(encoding="utf-8"))
        errors, warnings = check(f.stem, p)
        if p.get("o") in order:
            errors.append(f"same order as {order[p['o']]}")
        order[p.get("o")] = f.stem
        failed += len(errors)
        for e in errors:
            print(f"FIX   {f.stem}: {e}")
        for w in warnings:
            print(f"LOOK  {f.stem}: {w}")
    print(f"{len(files)} paragraphs, {failed} to fix")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
