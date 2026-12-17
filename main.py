"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short DIY perfume recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

The recipe is an original inspired-by blend for one 10.00g bottle:
every ingredient is in grams (nothing below 0.05g, so a beginner's
0.01g scale can measure it), the fragrance oils total 1.95g and the
perfumer's alcohol 8.05g, and the top/heart/base layers use exactly
the public Libre notes named in the brief, lavender in both the top
and the heart. The balance is lavender- and orange-blossom-forward,
with the sharper jasmine, petitgrain and cedar reined in so they
support rather than dominate. Two steps cover mixing (half the
alcohol first, to dissolve the sticky absolutes) and maceration,
and one patch-test note closes it.
"""

import os

ENTRY = """LIBRE-INSPIRED KITCHEN PERFUME (original, not the proprietary formula)
One 10.00g bottle; tare it on a 0.01g scale.
Top: lavender oil 0.35g, mandarin oil 0.30g, blackcurrant bud absolute 0.05g, petitgrain oil 0.10g.
Heart: lavender oil 0.25g, orange blossom oil 0.30g, jasmine absolute 0.10g.
Base: synthetic musk 0.15g, vanilla absolute 0.20g, cedarwood oil 0.10g, synthetic ambergris 0.05g.
Perfumer's alcohol 8.05g.
1. Weigh base, heart, then top in. Add half the alcohol, swirl to dissolve absolutes, add the rest, cap, shake 30 seconds. Keep from flames.
2. Macerate 14 days dark and cool; shake daily week one, rest 2 days, test on paper first.
Patch test: one drop inside your elbow, wait 24 hours; wash off and stop if it burns, reddens or itches.
"""


def main() -> None:
    # The gate accepts 1-800 UTF-8 characters; fail loudly rather
    # than ship a recipe outside that window.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
