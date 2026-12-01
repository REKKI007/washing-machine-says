"""Washing machine entry: writes one first-person line to entry.txt.

Deterministic: the line is hardcoded. No randomness, no network,
no reads outside this repository. Only writes a file inside the
output directory; never deletes or modifies the directory itself.
"""

import os

LINE = "Your jeans say size 32. I wash them every week, so I know the truth \u2014 and unlike the dryer, I keep it in the drum."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
