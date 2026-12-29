#!/usr/bin/env python3
"""Copy the Plasma Keyboard layouts to the home folder and add a key row
(Esc, Tab, arrows) to the chosen languages.

Usage: add-keyboard-row.py [--dest DIR] [LOCALE ...]     default: fallback de_DE
Refuses to touch an existing destination.
"""
import argparse
import pathlib
import shutil
import sys

SRC = pathlib.Path("/usr/share/plasma/keyboard/layouts")
KEYS = [("Escape", "Esc", False), ("Tab", "Tab", False), ("Left", r"\u2190", True),
        ("Down", r"\u2193", True), ("Up", r"\u2191", True), ("Right", r"\u2192", True)]


def key(name, label, repeat):
    return f"""        Key {{
            key: Qt.Key_{name}
            displayText: "{label}"
            repeat: {str(repeat).lower()}
            noModifier: true
            functionKey: true
            highlighted: true
        }}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dest", type=pathlib.Path,
                    default=pathlib.Path.home() / ".local/share/plasma/keyboard/layouts")
    ap.add_argument("locales", nargs="*", default=["fallback", "de_DE"])
    a = ap.parse_args()
    if a.dest.exists():
        sys.exit(f"{a.dest} already exists. Move it away first.")
    marker = "    KeyboardRow {\n"
    row = marker + "".join(key(*k) for k in KEYS) + "    }\n"
    patched = {}
    for loc in a.locales:
        f = SRC / loc / "main.qml"
        if not f.is_file():
            sys.exit(f"No layout {f}")
        text = f.read_text(encoding="utf-8")
        if marker not in text:
            sys.exit(f"Unexpected format: {f}")
        patched[loc] = text.replace(marker, row + marker, 1)
    shutil.copytree(SRC, a.dest)
    for loc, text in patched.items():
        (a.dest / loc / "main.qml").write_text(text, encoding="utf-8")
    print(f"Wrote {a.dest} (key row added to: {', '.join(patched)})")


if __name__ == "__main__":
    main()
