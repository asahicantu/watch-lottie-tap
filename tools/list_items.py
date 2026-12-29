"""Writes the list of all categories and items in the README, from the app's catalog.json.

Run it after changing the catalog:  python tools/list_items.py
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG = os.path.join(ROOT, "app", "src", "main", "assets", "catalog.json")
README = os.path.join(ROOT, "README.md")
START, END = "<!-- items: written by tools/list_items.py -->\n", "<!-- end of items -->\n"
LANGUAGES = ("english", "spanish", "norwegian")


def render(categories):
    lines = ["| Category | Español | Norsk | Items | With a sound file |", "|---|---|---|---|---|"]
    for c in categories:
        sounds = sum("sound" in item for item in c["items"])
        lines.append("| %s | %d | %d |" % (" | ".join(c["names"][k] for k in LANGUAGES), len(c["items"]), sounds))
    lines.append("| **Total** | | | **%d** | **%d** |" % (
        sum(len(c["items"]) for c in categories),
        sum("sound" in item for c in categories for item in c["items"])))
    for c in categories:
        lines += ["", "<details>", "<summary><b>%s</b> (%d)</summary>" % (c["names"]["english"], len(c["items"])), "",
                  "| | English | Español | Norsk | Sound file |", "|---|---|---|---|---|"]
        for number, item in enumerate(c["items"], 1):
            names = " | ".join(item["texts"][k]["name"] for k in LANGUAGES)
            lines.append("| %d | %s | %s |" % (number, names, "yes" if "sound" in item else ""))
        lines += ["", "</details>"]
    return "\n".join(lines) + "\n"


def main():
    with open(CATALOG, encoding="utf-8") as handle:
        categories = json.load(handle)["categories"]
    with open(README, encoding="utf-8") as handle:
        text = handle.read()
    before, rest = text.split(START)
    after = rest.split(END)[1]
    with open(README, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(before + START + "\n" + render(categories) + "\n" + END + after)
    print("listed %d items in README.md" % sum(len(c["items"]) for c in categories))


if __name__ == "__main__":
    main()
