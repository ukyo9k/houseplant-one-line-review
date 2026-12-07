#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the one-line review our houseplant would give its caretaker
to /output/entry.txt, then re-reads the file and asserts the written
bytes match the intended line and the length is 1-199 characters.

Draft history (revised in-session):
  D1: "You water me on the same schedule you water your ambitions —
       roughly never, and only when guests are coming."
       (108 chars; decent, but the ambitions joke is familiar.)
  D2: "I've learned to photosynthesize off your phone screen and the
       occasional guilt-splash of leftover tea."
       (102 chars; fresher image, but the punch lands soft.)
  D3 (final): "One ice cube, three weeks of silence, and a windowsill
       facing a brick wall — I'm still alive out of spite, not
       gratitude."
       (121 chars; specific, fresh details — ice-cube watering, a
       brick-wall view — and the plant's voice lands cleanest.)
"""

LINE = (
    "One ice cube, three weeks of silence, and a windowsill facing "
    "a brick wall \u2014 I'm still alive out of spite, not gratitude."
)


import os


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 199, f"line must be 1-199 chars, got {len(LINE)}"
    assert LINE.strip() == LINE, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    assert written == data, "written bytes do not match the intended line"
    assert len(written) == len(data), "written length mismatch"
    print(f"Wrote {len(written)} bytes to /output/entry.txt")


if __name__ == "__main__":
    main()
