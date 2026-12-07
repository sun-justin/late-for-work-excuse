"""One Line Only: The Late-for-Work Excuse Contest.

Writes the single funniest late-for-work excuse to entry.txt.
Stdlib only.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a goose stole my shoe at the bus stop and "
    "made me apologise to it in front of a school trip."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
