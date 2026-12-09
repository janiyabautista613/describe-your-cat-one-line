"""Describe Your Cat in One Line — make.fun entry.

Writes one line (at most 200 characters) describing the cat to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to ./output/entry.txt).
Stdlib only.
"""

import os

LINE = (
    "Mingming, my grey tabby with one torn ear, wakes me at 4 a.m. by "
    "sitting on my chest, then steals my chair the second I stand and "
    "guards it like rent is due \u2014 and the basil never stood a chance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
