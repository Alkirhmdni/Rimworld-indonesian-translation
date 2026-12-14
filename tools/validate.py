#!/usr/bin/env python3
"""Validasi statis repo terjemahan RimWorld Bahasa Indonesia.

Dijalankan tanpa dependensi eksternal (hanya pustaka standar Python).
Pemeriksaan:
  1. Semua file .xml dapat di-parse.
  2. Tidak ada key duplikat di dalam satu file.
  3. Tidak ada newline/tab literal di dalam nilai (wajib \\n dan \\t).
  4. Kurung kurawal { } seimbang dan token {..} tidak bersarang.
  5. Token [..] seimbang.
  6. Komentar <!-- EN: ... --> tidak memuat "--".
"""

from __future__ import annotations

import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", ".github", "tools", "About", "build"}

BRACE_TOKEN = re.compile(r"\{\{[^{}]*\}\}|\{[^{}]*\}")
BRACKET_TOKEN = re.compile(r"\[[^\[\]]*\]")


def braces_ok(value: str) -> bool:
    rest = BRACE_TOKEN.sub("", value)
    return "{" not in rest and "}" not in rest


def brackets_ok(value: str) -> bool:
    rest = BRACKET_TOKEN.sub("", value)
    return "[" not in rest and "]" not in rest


def iter_xml(root: str):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            if name.endswith(".xml"):
                yield os.path.join(dirpath, name)


def check_file(path: str) -> list[str]:
    rel = os.path.relpath(path, ROOT)
    errors: list[str] = []

    try:
        with open(path, encoding="utf-8") as handle:
            text = handle.read()
        tree = ET.fromstring(text)
    except (OSError, UnicodeDecodeError, ET.ParseError) as exc:
        return [f"{rel}: XML tidak valid: {exc}"]

    # 6. komentar tidak boleh memuat "--"
    for comment in re.findall(r"<!--(.*?)-->", text, flags=re.S):
        if "--" in comment:
            errors.append(f"{rel}: komentar memuat '--'")

    # 2. key duplikat pada anak langsung root
    seen: set[str] = set()
    for child in tree:
        if child.tag in seen:
            errors.append(f"{rel}: key duplikat <{child.tag}>")
        seen.add(child.tag)

    # 3-5. nilai
    for element in tree.iter():
        if len(element):
            continue
        value = element.text or ""
        if "\n" in value or "\r" in value or "\t" in value:
            errors.append(f"{rel}: newline/tab literal pada <{element.tag}>")

        if not braces_ok(value):
            errors.append(f"{rel}: kurung kurawal/token {{..}} tidak valid pada <{element.tag}>")

        if not brackets_ok(value):
            errors.append(f"{rel}: kurung siku/token [..] tidak valid pada <{element.tag}>")

    return errors


def main() -> int:
    files = sorted(iter_xml(ROOT))
    errors: list[str] = []
    for path in files:
        errors.extend(check_file(path))

    print(f"XML diperiksa : {len(files)}")
    if errors:
        print(f"Masalah       : {len(errors)}")
        for error in errors:
            print("  -", error)
        return 1

    print("Masalah       : 0")
    print("OK: semua pemeriksaan statis lulus.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
