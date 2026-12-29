#!/usr/bin/env python3
"""Build the Desktop Mode controller layout from Valve's own template.

Usage: make-steam-layout.py OUTPUT.vdf [--template FILE]
Changes: R2 = Space, L2 = Meta+F11 on press / Meta+F12 on release,
left trackpad click = right mouse button. Only writes OUTPUT.vdf.
"""
import argparse
import pathlib
import re
import sys

T = pathlib.Path.home() / ".local/share/Steam/controller_base/desktop_neptune.vdf"


def activator(name, binding, settings):
    p = "\t" * 5
    s = "".join(f'{p}\t\t"{k}"\t\t"{v}"\n' for k, v in settings)
    return (f'{p}"{name}"\n{p}{{\n{p}\t"bindings"\n{p}\t{{\n{p}\t\t"binding"\t\t"{binding}"\n'
            f'{p}\t}}\n{p}\t"settings"\n{p}\t{{\n{s}{p}\t}}\n{p}}}\n')


L2 = (activator("Full_Press", "key_press LEFT_WINDOWS",
                [("haptic_intensity", 2), ("delay_end", 200)])
      + activator("start_press", "key_press F11", [("delay_start", 50)])
      + activator("release", "key_press F12", [("delay_start", 50)]))


def edit_group(text, gid, pattern, new):
    """Replace exactly one match of pattern inside the group with this id."""
    for m in re.finditer(r'^\t"group"\n\t\{\n.*?^\t\}\n', text, re.M | re.S):
        if re.search(rf'^\t\t"id"\t\t"{gid}"$', m[0], re.M):
            block, n = re.subn(pattern, lambda _: new, m[0], flags=re.M | re.S)
            if n != 1:
                sys.exit(f"Group {gid}: expected 1 match, found {n}. Template has changed.")
            return text[:m.start()] + block + text[m.end():]
    sys.exit(f"Group {gid} not found. Template has changed.")


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("output", type=pathlib.Path)
    ap.add_argument("--template", type=pathlib.Path, default=T)
    a = ap.parse_args()
    if a.output.exists():
        sys.exit(f"{a.output} already exists.")
    text = a.template.read_text(encoding="utf-8")   # also turns CRLF into LF
    text = edit_group(text, 4, r'^\t{5}"Full_Press"\n\t{5}\{\n.*?^\t{5}\}\n', L2)
    text = edit_group(text, 5, r"mouse_button LEFT", "key_press SPACE")
    text = edit_group(text, 26, r"mouse_button MIDDLE", "mouse_button RIGHT")
    text = text.replace('"Desktop Configuration"', '"Desktop + Claude Voice (R2)"', 1)
    a.output.write_text(text, encoding="utf-8")
    print(f"Wrote {a.output}")


if __name__ == "__main__":
    main()
