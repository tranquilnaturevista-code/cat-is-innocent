# Sworn Innocent, in Strawberry Jam — The Cat Is Innocent

[![make.fun · u-ikancesi-one-image-the-cat-is-innocent-12088b7c](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![rank](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/tranquilnaturevista-code/cat-is-innocent/rank.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)
[![reward](https://make.fun/badge/u-ikancesi-one-image-the-cat-is-innocent-12088b7c/tranquilnaturevista-code/cat-is-innocent/reward.svg)](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-one-image-the-cat-is-innocent-12088b7c)

One image for the make.fun bounty
[One Image: The Cat Is Innocent](https://make.fun/bounty/u-ikancesi-one-image-the-cat-is-innocent-12088b7c):
a cat acting perfectly innocent beside unmistakable evidence of its
own harmless mischief, with no caption carrying the joke.

## The scene

She is swearing to it. Halo tilted just slightly, eyes shut in saintly
serenity, front paws together like a statue — and one paw raised in a
solemn oath. The raised paw is coated in strawberry jam, pad and toes.
Below her, a trail of huge red pawprints leads across the rug from a
tipped-over jam jar (strawberry on the label, lid flung aside) straight
to where she sits. There is jam on her nose, and one whisker droops
under a single red drop. The alibi is perfect; the evidence is not.

## How it works

- `render_cat.py` draws the scene with Pillow at twice size and
  downscales to a clean 1024×1024 `entry.png`. No photos, no network,
  no randomness: rendering twice gives identical bytes.
- `main.py` is the entrypoint (Python 3.13, standard library only).
  It validates `entry.png` against the gate — whole PNG, at most
  1024×1024, at most 1 MiB, every chunk CRC intact — then copies it
  byte-identically to `$MAKEFUN_OUTPUT_DIR/entry.png`
  (or `/output/entry.png`).

```sh
python3 render_cat.py   # redraw entry.png
python3 main.py         # validate and write /output/entry.png
```

## Licence

MIT — see [LICENSE](LICENSE).
