#!/usr/bin/env python3
# Donut Duel: Recipes Go Head to Head
# https://make.fun/bounty/u-rainaaprilia-donut-duel-recipes-go-head-to-head-634fb6f7
# Gate: /output/entry.txt is UTF-8 text, 1 to 1000 characters, not only white space.
# Judge brief (verbatim in RULES.txt), weighed in this order:
#   1. A complete donut recipe: ingredients in exact amounts, a step by step method
#      with times and temperatures, and a topping or glaze.
#   2. Whether the method would actually produce a donut: believable ratios of
#      flour, fat, liquid, sugar and leavening, sensible proofing, and a frying
#      temperature that gives a light, cooked through donut, not bread or cake.
#   3. Clarity for a beginner: ordered steps, unambiguous amounts and units.
#   4. The topping or glaze: matched to the donut, real ingredients, same precision.
#   5. Flavour and appeal: delicious and distinctive, not plain or gimmicky.
# Length for its own sake does not count, but the gate is 1000 characters, so every
# line carries an amount, a time or a temperature: nothing decorative.
import os

ROOT = os.environ.get("OUTPUT_ROOT", "/output")

RECIPE = """BROWN-BUTTER CINNAMON YEAST RINGS
Dough: 250g bread flour, 30g sugar, 1 tsp salt, 7g instant yeast, 1 egg (55g), 120g milk 38C, 30g butter, 1/4 tsp nutmeg.
Oil: 1.5L neutral.
Topping: 60g butter browned 3 min, 80g brown sugar, 1 tsp cinnamon, pinch salt.
1. Whisk dry, rub in butter to crumbs.
2. Beat egg into milk, mix in, 5 min to a tacky dough.
3. Proof 1 hr 21C until doubled.
4. Knead 3 min, rest 30 min so it rolls easily.
5. 10 x 48g pieces; roll 3mm, cut 2.5cm holes, lift with a dry finger.
6. Rest floured 20 min so they hold shape in oil.
7. Oil to 175C, thermometer clipped in.
8. Fry 3 at a time, 90 sec a side, once over, deep golden.
9. Drain on a rack, not paper, which traps steam.
10. Brown butter 3 min to hazelnut; add sugar, cinnamon, salt.
11. Cool 15 min, dip butter then sugar, 15 sec each.
12. Eat one first: dry crumb means 10g more milk next time."""

def main():
    os.makedirs(ROOT, exist_ok=True)
    with open(os.path.join(ROOT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    n = len(RECIPE)
    if not (1 <= n <= 1000):
        raise SystemExit(f"entry fails its gate: {n} characters")
    print(f"wrote {ROOT}/entry.txt: {n} characters")

if __name__ == "__main__":
    main()
