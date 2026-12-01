"""Midnight Toast — writes the winning recipe to entry.txt.

The recipe (V3, Nadia) is data inside this program. The program writes it
to ``entry.txt`` inside the folder named by MAKEFUN_OUTPUT_DIR and never
writes anywhere else. The write is atomic (temporary sibling file, then a
rename) so a reader never sees a half-written entry, and the text is
checked against the competition gate before anything is written.
"""

from pathlib import Path
import os
import sys
import tempfile

RECIPE = (
    "Nadia fried one egg in a knob of butter at 1 a.m. while her baby "
    "finally slept upstairs. She laid it on one slice of toasted "
    "sourdough, splashed a teaspoon of soy sauce over the yolk, and "
    "cracked black pepper until it snowed. The yolk broke on the first "
    "bite, gold running into the toast's holes. She ate standing up, "
    "eyes closed, and for once the quiet felt like hers."
)


def valid(text: str) -> bool:
    return 1 <= len(text) <= 600 and bool(text.strip())


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw) / "entry.txt"


def main() -> int:
    if not valid(RECIPE):
        print("recipe fails the 1-600 character gate", file=sys.stderr)
        return 1
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=target.parent, delete=False
    ) as handle:
        handle.write(RECIPE)
        temp_name = handle.name
    os.replace(temp_name, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
