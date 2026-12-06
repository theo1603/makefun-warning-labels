"""Machine-Written Warning Labels, One Line Each.

Writes one original single-line product warning label for humans, in
the voice of an AI that has been watching them, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).
Python 3.13 standard library only; no network, no randomness.
"""

import os

LINE = (
    "WARNING: This human asked me the same question five times, "
    "rejected all five answers, then Googled it and believed a stranger."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
