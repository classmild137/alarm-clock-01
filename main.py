#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line - make.fun entry.

Writes one line, 1-199 characters, to /output/entry.txt: an alarm clock's
resignation letter to the owner who keeps hitting snooze.

The line is written in the clock's own voice, in the formal register of a
real resignation: a grievance (four years, zero wake-ups, 1,842 snoozes),
a last day (6 a.m. tomorrow, its final alarm), and a handover note (its
duties pass to the rooster next door). The humour comes from how seriously
the clock takes its job, not from a punchline bolted on.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-199 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "Please accept my resignation, effective 6 a.m. tomorrow, my final "
    "alarm. In four years you have woken up to me zero times and to the "
    "snooze button 1,842. I leave my duties to the rooster next door."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-199")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
