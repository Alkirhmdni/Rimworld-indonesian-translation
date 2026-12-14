#!/usr/bin/env python3
"""Bangun paket mod RimWorld dari struktur repo per-DLC.

Hasil:
  build/RimWorld-Indonesian-Language-Pack/
    About/About.xml
    About/Preview.png
    README-ID.txt
    Languages/Indonesian/
      LanguageInfo.xml
      LangIcon.png
      DefInjected/...
      Keyed/...
      Strings/...

File Core mempertahankan namanya. File DLC lain diberi awalan "<DLC>_"
agar tidak bentrok saat digabung ke satu folder bahasa.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DLCS = ["Core", "Royalty", "Ideology", "Biotech", "Anomaly", "Odyssey"]
PACK_NAME = "RimWorld-Indonesian-Language-Pack"


def copy_tree(src: str, dst: str, prefix: str | None) -> int:
    count = 0
    for dirpath, _dirnames, filenames in os.walk(src):
        rel = os.path.relpath(dirpath, src)
        target_dir = dst if rel == "." else os.path.join(dst, rel)
        os.makedirs(target_dir, exist_ok=True)
        for name in filenames:
            if prefix and name.endswith(".xml"):
                out_name = f"{prefix}_{name}"
            else:
                out_name = name
            shutil.copy2(os.path.join(dirpath, name), os.path.join(target_dir, out_name))
            count += 1
    return count


def build(out_root: str) -> str:
    pack = os.path.join(out_root, PACK_NAME)
    if os.path.isdir(pack):
        shutil.rmtree(pack)
    lang = os.path.join(pack, "Languages", "Indonesian")
    os.makedirs(lang, exist_ok=True)

    shutil.copytree(os.path.join(ROOT, "About"), os.path.join(pack, "About"))
    for name in ("README-ID.txt",):
        shutil.copy2(os.path.join(ROOT, name), os.path.join(pack, name))
    for name in ("LanguageInfo.xml", "LangIcon.png"):
        shutil.copy2(os.path.join(ROOT, name), os.path.join(lang, name))

    total = 0
    for dlc in DLCS:
        base = os.path.join(ROOT, dlc)
        if not os.path.isdir(base):
            print(f"lewati {dlc}: folder tidak ada", file=sys.stderr)
            continue
        prefix = None if dlc == "Core" else dlc
        for kind in ("DefInjected", "Keyed", "Strings"):
            src = os.path.join(base, kind)
            if not os.path.isdir(src):
                continue
            total += copy_tree(src, os.path.join(lang, kind), prefix)
        print(f"{dlc}: selesai")

    print(f"Total file disalin: {total}")
    print(f"Paket: {pack}")
    return pack


def main() -> int:
    parser = argparse.ArgumentParser(description="Bangun paket mod Bahasa Indonesia.")
    parser.add_argument(
        "--out",
        default=os.path.join(ROOT, "build"),
        help="folder keluaran (default: build/)",
    )
    parser.add_argument(
        "--zip",
        action="store_true",
        help="buat arsip zip di samping folder paket",
    )
    args = parser.parse_args()

    pack = build(os.path.abspath(args.out))
    if args.zip:
        archive = shutil.make_archive(pack, "zip", os.path.dirname(pack), PACK_NAME)
        print(f"Zip: {archive}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
