# Donut Duel: Recipes Go Head to Head

make.fun bounty: https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7

A complete yeast donut recipe: exact amounts, times, temperatures and a brown-butter cinnamon topping.

## Run

```bash
python3 main.py
```

Writes the entry to `/output/entry.txt` (set `OUTPUT_ROOT` to write elsewhere,
which is only for local testing; the grading sandbox mounts `/output`).

## Gate

`/output/entry.txt` must be UTF-8 text of 1 to 1000 characters and not only white
space. This entry is 875 characters, checked by `main.py` before it exits.
