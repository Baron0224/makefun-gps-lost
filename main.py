#!/usr/bin/env python3
"""Write this entry's one line of GPS dialogue to /output/entry.txt.

Stdlib only. The line is a single line of UTF-8 text in the GPS's own
voice, first person, admitting it is lost, inside the bounty's gate of
1 to 200 characters. The file is written with no trailing newline so
the counted length is exactly the line's length.
"""

from pathlib import Path

LINE = "Recalculating… okay, full honesty: I have no idea where we are right now — but turn left in 200 meters. I'm very confident about that part."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    # No trailing newline: the gate counts the file's characters, so the
    # file must hold exactly the line, nothing more.
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out} ({len(text)} chars)")

if __name__ == "__main__":
    main()
