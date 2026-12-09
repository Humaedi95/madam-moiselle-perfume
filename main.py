#!/usr/bin/env python3
"""Madam Moiselle Perfume - DIY Recipe.

Writes one short original 'inspired by' DIY perfume recipe to
/output/entry.txt (or $ENTRY_OUTPUT when set for local testing).
Only the Python standard library is used.
"""

import os

RECIPE = (
    "Madam Moiselle: 30ml alcohol: 3 drops orange, 2 mandarin, "
    "2 bergamot, 2 orange blossom; 2 Turkish rose, 2 jasmine, "
    "1 ylang ylang, 1 mimosa; 2 patchouli, 2 vanilla, 1 vetiver, "
    "1 tonka, 1 white musk, 1 opoponax. Rest 4 wks, shake weekly, "
    "filter. Patch-test; avoid eyes, broken skin"
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE)
    print(f"Wrote {len(RECIPE)} characters to {out_path}")


if __name__ == "__main__":
    main()
