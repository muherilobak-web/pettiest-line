# A tiny program that delivers the pettiest line a program ever
# delivered: one sentence about a CAPTCHA failing the user over a
# sliver of a traffic light. It writes that sentence, and nothing
# else, to entry.txt inside the output directory named by
# MAKEFUN_OUTPUT_DIR.

import os
import sys

LINE = "The CAPTCHA failed me for missing the traffic light hiding in the corner of the last square."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = os.path.join(output_dir, "entry.txt")
    # Create the output folder if the harness hasn't made it yet.
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
