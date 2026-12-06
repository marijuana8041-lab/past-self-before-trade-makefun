#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes one line (<=280 chars) to /output/entry.txt.
The warning is specific and checkable: euphoria in the group chat
is the tell, silence by Monday is the aftermath, and you are the
exit liquidity. The joke lands on who pays for the trade.
It is the one warning that would have saved the account.
"""

import os

LINE = (
    "Don't buy the top because the group chat is euphoric \u2014 the same "
    "people will be silent by Monday, and you'll be the exit liquidity."
)


def main():
    # Gate: /output/entry.txt must be 1-280 chars of UTF-8 text.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, must be 1-280"
    assert LINE.strip() == LINE, "line must not start or end with whitespace"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)}-char entry to {out_path}:")
    print(LINE)


if __name__ == "__main__":
    main()
