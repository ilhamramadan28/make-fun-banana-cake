#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the complete recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic, pure stdlib, no network.
"""
import os

RECIPE = (
    "ONE-POUND BANANA CAKE\n"
    "1 lb (454 g) plain flour; 1 lb (454 g) unsalted butter, softened; "
    "1 lb (454 g) caster sugar; 1 lb (454 g) eggs (about 8, beaten); "
    "1 lb (454 g) very ripe bananas, mashed (about 4 large).\n"
    "Heat oven to 180 C (350 F). Grease and line a 9-inch round tin.\n"
    "1. Cream butter and sugar 4 min until pale and fluffy.\n"
    "2. Beat in eggs a little at a time, then fold in the banana.\n"
    "3. Sift in flour, 1 tsp baking powder and a pinch of salt; fold gently "
    "until just combined.\n"
    "4. Bake 55-60 min until a skewer comes out clean and the top springs back.\n"
    "5. Cool in tin 10 min, then turn out. Slice warm: golden crust, tender, "
    "moist crumb, deep banana aroma.\n"
    "VARIATIONS: Stir in 100 g dark chocolate chips for a choc-banana loaf. "
    "Or brown the butter and add cinnamon for a caramel note.\n"
    "TIPS: Use bananas speckled black - underripe fruit gives no flavour. "
    "Do not overmix once the flour is in, or the crumb turns tough. "
    "If the top browns early, tent with foil so the middle rises evenly."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
