"""Kitchen Perfumery: An Inspired-by Libre Recipe.

Writes one short DIY perfume recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it).

The recipe is an original inspired-by blend for one 10.00g bottle:
every ingredient is in grams (nothing below 0.05g, so a beginner's
0.01g scale can measure it), the fragrance oils total 1.95g and the
perfumer's alcohol 8.05g, and the top/heart/base layers use exactly
the public Libre notes named in the brief, lavender in both the top
and the heart. Two steps cover mixing and maceration, and one
patch-test note closes it.
"""

import os

ENTRY = """LIBRE-INSPIRED KITCHEN PERFUME (original, not the proprietary formula)
Makes one 10.00g bottle. Weigh on a 0.01g scale.
Top: lavender oil 0.30g, mandarin oil 0.35g, blackcurrant bud absolute 0.05g, petitgrain oil 0.15g.
Heart: lavender oil 0.20g, orange blossom oil 0.25g, jasmine absolute 0.15g.
Base: synthetic musk 0.15g, vanilla absolute 0.15g, cedarwood oil 0.15g, synthetic ambergris 0.05g.
Perfumer's alcohol 8.05g.
1. Put base, then heart, then top oils in the bottle; add the alcohol, cap and shake 30 seconds.
2. Macerate 14 days in a dark, cool cupboard, shaking once daily; rest 2 days before spraying.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not use it if redness or itching appears.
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
