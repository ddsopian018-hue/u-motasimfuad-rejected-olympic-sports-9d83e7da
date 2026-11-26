"""Rejected Olympic Sports entry.

Writes one funny single-line sport the Olympics turned down to
entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
Pure standard library, deterministic: the same line every run.

The joke: a sprint to the back of the queue, then six hours of
standing still — the twist (points docked for sighing) lands
before the line ends, and a broadcaster could read it deadpan.
"""

import os

LINE = (
    "Competitive queueing: athletes sprint to the back of a "
    "four-hundred-metre line, then stand perfectly still for six "
    "hours while judges deduct points for sighing."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
