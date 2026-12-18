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

The proportions follow the public note pyramid, not any proprietary formula: a small pear-and-pink-pepper opening for the bright, spicy first impression, coffee as the dark signature note kept under the vanilla so it reads as sweet coffee rather than an ashtray, jasmine and orange blossom for the white-floral heart, and a vanilla-led base where patchouli and cedar add the woody depth without turning muddy. The eight materials sum to exactly 3.0g in 27.0g of 96% perfumer's alcohol, a 30g batch at 10% eau de parfum strength, and every amount is a multiple of 0.1g so a beginner can weigh it on an ordinary kitchen scale. Heavy absolutes go into the alcohol first so they dissolve before the volatile top notes arrive; fourteen days of dark maceration plus a three-day rest is a realistic minimum for the coffee and vanilla to meld. The patch test closes the recipe because absolutes can sensitize skin, and the flammability and sunlight notes cover the two beginner mistakes that matter most.
