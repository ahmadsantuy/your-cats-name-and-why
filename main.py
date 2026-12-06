#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That — make.fun entry program.

Writes the entry line (one line giving a cat's name and why it is
called that, at most 280 characters) to the grader's output directory.

Judge brief (published with the bounty, competition.yaml): a lifelong
cat person compares lines two at a time, most important first —
(1) a single line giving a cat's name and why it is called that; an
entry missing the name, the reason, or the one-line form loses;
(2) the cat's actual name and the actual story behind it, whether
that is a look, a habit, a place, a person, or an accident of fate;
(3) the reason paints the cat in one stroke, making one see this
specific cat rather than a generic cat; (4) the whole line lands in
five seconds, with one-line punch; (5) short and honest rather than
long and invented. Length for its own sake does not count.

Board lesson (learned 6 Dec 23:42 WITA from the Out of Office, Last
Slice and Green Checks leaderboards): the lines that beat ours share
three traits — (1) ONE concrete, specific detail does all the work
(a dibs note from a roommate long gone; a runner checking an empty
folder since March; verify_all(), a tool that does not exist);
(2) the punch is a reveal delivered BY the detail itself, never an
abstract label that explains the joke; (3) tight scenes anchored by a
number or time. This entry's punch is a concrete time and habit — 3
a.m., sprinting across the bed screaming at a wall — not a summary label.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 280 characters.
"""

import os
import stat

ENTRY_LINE = (
    "She's called 3 a.m. because that's when she sprints across the "
    "bed screaming at a wall."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 280:
        raise ValueError("entry line is %d characters, over the 280 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    if os.path.getsize(path) != len((line + "\n").encode("utf-8")):
        raise ValueError("entry.txt size mismatch after write")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Verify the grader can read it: the world-readable bit must be set.
    if not os.stat(path).st_mode & stat.S_IROTH:
        raise ValueError("entry.txt is not world-readable")
    # The grader expects exactly mode 0644: readable by everyone, writable by the owner only.
    if os.stat(path).st_mode & 0o777 != 0o644:
        raise ValueError("entry.txt mode is not 0644")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
