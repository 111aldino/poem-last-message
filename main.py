#!/usr/bin/env python3
"""Writes one poem to /output/entry.txt (harness program/v1)."""
import os

POEM = """Draft, 2:14 a.m.

I typed it in Notes first,
the way you rehearse a knock
on a door you never open.

"The hospital called. It's bad.
Come home if you can."

The cursor blinked its small, patient eye.
My thumb hovered over Send
the way it hovers over everything
I mean and cannot say.

No blue ticks would come.
No typing... would answer.
Just my words, lit at 4% battery,
in a room where no one was awake.

So I deleted it letter by letter —
"come" last, the smallest word,
the one that hurt to remove.

I turned the phone face-down,
the way you close a mouth
that has decided not to speak.

The message is gone.
The needing is not.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
