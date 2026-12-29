"""Copies auditioned critter sounds into the app and wires them up.

    python tools/wire_sounds.py                # wire every critter with a sound
    python tools/wire_sounds.py --only cat dog  # a subset
    python tools/wire_sounds.py --dry-run       # show what would change, write nothing

Picks up `sounds/<id>.<ext>` — the single file you have already chosen by ear
as the winner (when `fetch_sounds.py` ran with `--candidates N > 1`, the
candidates land in `sounds/<id>/` for audition; save the one you pick as
`sounds/<id>.<ext>` before running this). Copies it into
`app/src/main/assets/sounds/animals/<id>.<ext>` and names it as the `sound` of that
animal in `app/src/main/assets/catalog.json`.

A `sounds/<id>/` directory of un-auditioned candidates is left alone — this
script only ever touches a critter once a single winning file exists for it.
"""

import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOUNDS_DIR = os.path.join(ROOT, "sounds")
ASSETS_DIR = os.path.join(ROOT, "app", "src", "main", "assets")
OUT_DIR = os.path.join(ASSETS_DIR, "sounds", "animals")
CATALOG = os.path.join(ASSETS_DIR, "catalog.json")

# Same formats fetch_sounds.py can produce (see extension_for() there).
AUDIO_EXTENSIONS = (".ogg", ".mp3", ".wav", ".flac", ".oga", ".m4a")


def catalog_ids(text):
    animals = next(c for c in json.loads(text)["categories"] if c["id"] == "animals")
    return [item["id"] for item in animals["items"]]


def find_source(critter_id):
    """The single auditioned file at sounds/<id>.<ext>, or None."""
    for ext in AUDIO_EXTENSIONS:
        path = os.path.join(SOUNDS_DIR, critter_id + ext)
        if os.path.isfile(path):
            return path
    return None


def existing_sounds(critter_id):
    if not os.path.isdir(OUT_DIR):
        return []
    return [os.path.join(OUT_DIR, name) for name in os.listdir(OUT_DIR)
            if os.path.splitext(name)[0] == critter_id]


def copy_into_app(critter_id, source, dry_run):
    """
    A stale `cat.mp3` left behind by an earlier pick would stay in the app next
    to a fresh `cat.ogg`. Whatever else is filed under this id goes first.
    """
    ext = os.path.splitext(source)[1].lower()
    dest = os.path.join(OUT_DIR, critter_id + ext)
    stale = [path for path in existing_sounds(critter_id) if path != dest]
    if dry_run:
        for path in stale:
            print("  would remove %s" % os.path.relpath(path, ROOT))
        print("  would copy %s -> %s" % (os.path.relpath(source, ROOT),
                                          os.path.relpath(dest, ROOT)))
        return dest
    os.makedirs(OUT_DIR, exist_ok=True)
    for path in stale:
        os.remove(path)
    with open(source, "rb") as handle:
        data = handle.read()
    with open(dest, "wb") as handle:
        handle.write(data)
    return dest


def wire_catalog(text, sounds):
    """Names each sound under the animation of its animal. Edits the text, so the layout stays."""
    for critter_id, name in sounds.items():
        text = re.sub(
            r'(\n *)("animation": "animations/animals/%s\.json",)(\n *"sound": "[^"]*",)?' % critter_id,
            lambda m: '%s%s%s"sound": "sounds/animals/%s",' % (m.group(1), m.group(2), m.group(1), name),
            text,
        )
    return text


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="limit to these critter ids")
    parser.add_argument("--dry-run", action="store_true",
                        help="show what would change, write nothing")
    args = parser.parse_args()

    with open(CATALOG, "r", encoding="utf-8") as handle:
        original = handle.read()
    ids = catalog_ids(original)
    wanted = args.only or ids

    wired, un_auditioned, no_sound = {}, [], []
    for critter_id in wanted:
        if critter_id not in ids:
            print("%-11s not in catalog.json, skipping" % critter_id)
            continue
        source = find_source(critter_id)
        if source is None:
            if os.path.isdir(os.path.join(SOUNDS_DIR, critter_id)):
                un_auditioned.append(critter_id)
            else:
                no_sound.append(critter_id)
            continue
        dest = copy_into_app(critter_id, source, args.dry_run)
        print("%-11s %s -> %s" % (critter_id, os.path.relpath(source, ROOT),
                                    os.path.relpath(dest, ROOT)))
        wired[critter_id] = os.path.basename(dest)

    if wired:
        text = wire_catalog(original, wired)
        if text != original:
            if args.dry_run:
                print("\nwould update %s" % os.path.relpath(CATALOG, ROOT))
            else:
                with open(CATALOG, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(text)
                print("\nupdated %s" % os.path.relpath(CATALOG, ROOT))
        else:
            print("\n%s already wired for: %s" % (os.path.relpath(CATALOG, ROOT),
                                                    ", ".join(wired)))

    if un_auditioned:
        print("\nun-auditioned candidates only, nothing wired for: %s"
              % ", ".join(sorted(un_auditioned)))
        print("Pick the best clip from sounds/<id>/, save it as sounds/<id>.<ext>, "
              "and re-run.")
    if no_sound:
        print("\nno sound file at all for:", ", ".join(sorted(no_sound)))


if __name__ == "__main__":
    sys.exit(main())
