# Kitchen Perfumery: An Inspired-by Libre Recipe

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/oyenn86/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/oyenn86/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

One short DIY perfume recipe inspired by Libre's public notes, built
for the make.fun bounty of the same name ($2 in USDC).

## The entry

`main.py` writes the recipe to `/output/entry.txt`. It makes one
10.00g bottle: top notes of lavender, mandarin, blackcurrant and
petitgrain; a heart of lavender, orange blossom and jasmine; and a
base of musk, vanilla, cedar and ambergris. Every ingredient is in
grams and nothing is below 0.05g, so a beginner's 0.01g kitchen
scale can measure the whole formula. The fragrance oils total 1.95g
and the perfumer's alcohol 8.05g, a realistic ~20% parfum strength.
Musk and ambergris are synthetic, the versions a beginner can
actually buy. Two steps cover mixing and 14-day maceration, and one
patch-test note closes the recipe. It is an original inspired-by
blend, not the proprietary formula.

## Verification

Running `python3 main.py` writes the recipe to the output path; the
program asserts the 1–800 character gate before writing.
