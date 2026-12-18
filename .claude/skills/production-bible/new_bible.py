#!/usr/bin/env python3
"""Create productions/<slug>/bible.md from the template and add the project to INDEX.md.

Usage: python3 new_bible.py SLUG "Title" [--kolbo PROJECT_ID] [--root REPO_ROOT]
"""
import argparse
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("title")
    ap.add_argument("--kolbo", default="(none yet)")
    ap.add_argument("--root", default=os.path.abspath(os.path.join(HERE, "..", "..", "..")))
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a.slug):
        sys.exit("slug must be lowercase kebab-case, e.g. tesla-the-night")

    prod = os.path.join(a.root, "productions")
    folder = os.path.join(prod, a.slug)
    bible = os.path.join(folder, "bible.md")
    if os.path.exists(bible):
        sys.exit(f"already exists: {bible}")
    os.makedirs(folder, exist_ok=True)

    today = datetime.date.today().isoformat()
    with open(os.path.join(HERE, "template.md"), encoding="utf-8") as f:
        text = f.read()
    text = (text.replace("{TITLE}", a.title).replace("{SLUG}", a.slug)
                .replace("{KOLBO}", a.kolbo).replace("{DATE}", today))
    with open(bible, "w", encoding="utf-8") as f:
        f.write(text)

    index = os.path.join(prod, "INDEX.md")
    if not os.path.exists(index):
        with open(index, "w", encoding="utf-8") as f:
            f.write("# Productions\n\n| Project | Status | Kolbo project | Started | Bible |\n"
                    "|---|---|---|---|---|\n")
    with open(index, "a", encoding="utf-8") as f:
        f.write(f"| {a.title} | idea | {a.kolbo} | {today} | [bible]({a.slug}/bible.md) |\n")

    print(bible)


if __name__ == "__main__":
    main()
