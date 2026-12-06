#!/usr/bin/env python3
"""Last Slice, One Line — variant B: THE FRIDGE LIGHT.

The last slice of pizza left in the box, alone in the dark fridge,
speaking to the one audience it ever had: the fridge light.
Writes the single line to /output/entry.txt first, then to entry.txt
at the repo root (guarded, since the grader sandbox mounts the repo
read-only).

Final line: 135 characters / 137 UTF-8 bytes (gate: 1-140 chars).
Concept iterated v1-v8; shipped version twists "only fan" (the fridge
fan) and "leaves me in the dark" — the light is the slice's spotlight,
audience and only fan, and it dies right before the punchline.
"""

LINE = (
    "The fridge light is my spotlight, my audience, my only fan — "
    "and every night it leaves me in the dark the second I reach "
    "the punchline."
)


def main() -> None:
    line = LINE
    # Gate self-check: 1-140 characters, UTF-8.
    assert isinstance(line, str)
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    line.encode("utf-8")
    assert line.strip(), "line must not be only whitespace"

    data = (line + "\n").encode("utf-8")

    # Write to /output FIRST (the grader reads this).
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)

    # Repo-root copy: guarded, must never crash the run in a
    # read-only sandbox.
    try:
        with open("entry.txt", "wb") as f:
            f.write(data)
    except OSError:
        pass

    print(line)
    print(f"chars: {len(line)}")


if __name__ == "__main__":
    main()
