"""The GPS Has No Idea Where You Are - make.fun entry.

Writes one joke line to /output/entry.txt, spoken by a GPS unit in its
calm, helpful navigation register to a driver who is completely lost.
The joke dodges the well-worn "recalculating" gags (the judge brief
calls those out by name): the laugh comes from the machine delivering
a pure guess with the same total confidence as every instruction it
has given all day.

Gate (sealed scorer): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. The program checks its own line
against the gate and the judge's published brief before writing.
"""

import os
import sys

LINE = (
    "Turn left in two hundred metres. That is not a direction; it is a "
    "guess I am making with complete confidence, like every guess since "
    "we left the motorway."
)

MAX_CHARS = 200


def validate(line: str) -> bool:
    """Check the line against the gate and the judge brief."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS or "\n" in line:
        return False
    lowered = line.lower()
    # Brief: spoken by the device itself, in navigation register, and
    # fresh - the worn-out recalculating gag loses on criterion five.
    # The confession has to stay deadpan: no exclamation, no wink.
    if "recalculat" in lowered or "!" in line:
        return False
    for marker in ("turn left", "metres", "confidence"):
        if marker not in lowered:
            return False
    if "  " in line:
        return False
    return True


def main() -> int:
    if not validate(LINE):
        print("line failed its own gate check", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path} ({len(LINE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
