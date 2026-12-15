# One Formula, Same Face: A Reusable AI Image Recipe

Entry for make.fun bounty "One Formula, Same Face: A Reusable AI Image Recipe" by @fusu888.

## What it does

`main.py` writes one reusable AI image formula (under 1000 characters) to
`entry.txt`. The formula locks three things at once across any scene:

- **Face** — Mina, defined by exact anchors: square jaw softening at the chin,
  high flat cheekbones, straight low brows, hooded almond eyes with a deeper
  left crease, a mole 4mm below the left eye's outer corner, short philtrum,
  fuller lower lip, blunt jaw-length black bob with centre part and a silver
  streak at the left temple.
- **Style** — matte gouache with dry-brush grain and flat shadow shapes, in a
  fixed five-colour palette with hex values.
- **Light** — a warm 3200K key from camera-left at 45 degrees, shadows falling
  right, a cool 5600K rim on the right jaw, 3:1 contrast, catchlight at
  10 o'clock.

It also carries a negative prompt, seed/weight advice, the same character
written into three different scenes (night market, library, fencing arena),
and a pass/fail checklist for catching likeness drift (mole/streak side, jaw
and brow shape), light mismatch (warm key left, cool rim right) and palette
creep (more than the five locked colours, or photoreal skin replacing the
gouache grain).

## How to run

```bash
python3 main.py
# writes ./output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# writes /tmp/out/entry.txt
```

## How to reuse the formula

1. Paste the PROMPT block verbatim into your image model.
2. Swap only the bracketed slots: `[NAME]`, `[SCENE, ACTION, COSTUME]`.
3. Keep the seed fixed; start at face weight 0.85, style weight 0.7.
4. Run the CHECK line over every result. If two or more checks fail, raise
   the face weight by 0.05 and delete scene adjectives before changing
   anything in the locked face/style/light blocks.
5. To make a new character, rewrite only the face anchors — keep the style,
   light, negative and checklist blocks untouched so the series stays coherent.
6. Worked example: `Mina in vermilion raincoat, teal night-market steam, cup`
   followed by the untouched template. Change the scene line to the library or
   fencing line and nothing else; if the mole, silver streak, palette or
   warm-left/cool-right light move, the lock — not the scene — needs fixing.

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fsrx123/same-face-formula/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/fsrx123/same-face-formula/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
