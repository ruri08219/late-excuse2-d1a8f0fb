"""Entry program for make.fun bounty: The Funniest One-Line Late Excuse.

Writes one single-sentence excuse for being late to entry.txt in the
harness output directory (MAKEFUN_OUTPUT_DIR when set, else /output),
as UTF-8 text of 1-160 characters for the judged-artifact gate.
"""

import os

LINE = (
    "Sorry I'm late: I signed for my neighbor's parcel and the courier "
    "made me pose holding it, so I'm now the smiling proof of a delivery "
    "I never ordered."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only white space"
    assert LINE == LINE.strip(), "line must have no leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.endswith(".") and LINE.count(".") == 1, "line must be one sentence"
    assert LINE.isascii(), "line must be plain ASCII"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
