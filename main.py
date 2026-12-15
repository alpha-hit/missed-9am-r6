"""Round 6 one-line excuse for missing a 9 AM call.

Candidates drafted in-session:
1. Ready at 8:56, I held the lift for a sofa, rode wedged behind it
   to the basement, and climbed back 11 floors by 9:08.
2. Ready at 8:57 in a towel, I paused the washer for my one clean
   shirt; it held the door on 'drain' until 9:06.
   Rejected: very believable, but a domestic appliance hostage is a
   familiar family, and the towel detail risks reading as generic
   morning chaos rather than one sharp physical trap.
3. Ready at 8:55, I told the smart lock to 'lock everything' from the
   hallway; it did, with my phone charging inside.
   Rejected: the self-incriminating voice command is neat, but
   smart-home lock-outs are a crowded tech angle in a huge field,
   and it sits too close to earlier lock-out rounds.

Winner: candidate 1. It returns to the structure that scored best in
rounds 3-4 (ready early, precise timestamp, one absurd specific
physical blocker, self-incriminating twist last) with a fresh
blocker: his own politeness wedges him behind a sofa, the basement
detour is a morning a real person could live, and climbing back
11 floors by 9:08 is the sting. 117 characters, inside the 1-120
gate. No alarm, traffic, or oversleeping.
"""

import os

ENTRY = (
    "Ready at 8:56, I held the lift for a sofa, rode wedged behind "
    "it to the basement, and climbed back 11 floors by 9:08."
)


def main():
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate is 1-120")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-blank line")
    out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {path})")


if __name__ == "__main__":
    main()
