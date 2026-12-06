"""Write the entry line for make.fun's "The Line You Say When Prod Breaks at 5pm" bounty.

The line you say when production breaks at 5 p.m.: a 4:57 p.m. deploy,
a dead status page, and a straight face. The judge compares lines two at
a time; this one wins on a concrete time, a quoted excuse, and a second
failure. The program writes the line to
entry.txt under the output directory and nothing else, so two runs leave
byte-identical files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "Prod broke at 4:57 p.m. I told the team, 'Relax, it's just the Friday deploy,' then pushed the fix that took down the status page too."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 140:
        sys.exit("line must be 1 to 140 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
