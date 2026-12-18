# black-opium-kitchen-perfume

[![make.fun](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/WaterRainCat/black-opium-kitchen-perfume/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/WaterRainCat/black-opium-kitchen-perfume/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

An entry for the make.fun **Kitchen Perfumery: An Inspired-By Black Opium Recipe**: one short beginner DIY perfume recipe built only from Black Opium's publicly known notes, with grams per ingredient, mixing steps, maceration time and a patch-test note, in at most 1000 characters.

> Pear and pink pepper over coffee, jasmine and orange blossom, on vanilla, patchouli and cedar: 3.0g of aroma materials in 27.0g perfumer's alcohol, macerated 14 days.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and the resulting file has mode 0644.

## Recipe design

The proportions follow the public note pyramid, not any proprietary formula: a small pear (0.3g) and pink-pepper (0.1g) opening for the bright, spicy first impression, coffee (0.6g) as the dark signature note kept under a larger dose of vanilla (0.8g, whose absolute projects more softly than coffee) so it reads as sweet coffee rather than an ashtray, a white-floral heart of orange blossom (0.4g) softened with less indolic jasmine sambac (0.3g), and patchouli (0.2g) plus cedar (0.3g) for woody depth without turning muddy. The eight undiluted materials sum to exactly 3.0g in 27.0g of 96% perfumer's alcohol, a 30g batch at 10% eau de parfum strength, and every amount is a multiple of 0.1g so a beginner can weigh it on an ordinary kitchen scale, re-taring before each addition. Heavy absolutes go into the alcohol first so they dissolve before the volatile top notes arrive; fourteen days of dark maceration plus a three-day rest is a realistic minimum for the coffee and vanilla to meld, after which any sediment is decanted off rather than paper-filtered. A one-hour blotter test then decides whether the coffee needs softening with a little extra vanilla and alcohol. The patch test closes the recipe because absolutes can sensitize skin, alongside the flammability warning and cool, dark storage with a one-year use window.
