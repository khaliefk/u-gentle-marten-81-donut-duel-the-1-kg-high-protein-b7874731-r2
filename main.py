#!/usr/bin/env python3
"""Write the donut recipe entry to /output/entry.txt."""

RECIPE = """Brown Butter Donuts (1 kg high-protein flour)

Dough: 1 kg high-protein flour, 14 g instant yeast, 120 g sugar, 4 eggs (200 g), 420 ml warm milk (38 C), 110 g butter, 12 g salt, 2 tsp vanilla.

Mix flour, yeast, sugar. Add eggs, milk, vanilla; knead 12 min until smooth. Knead in butter, salt 5 min more until paper-thin when stretched.

Cover, proof 60 min warm until doubled. Shape 28 balls of 67 g, flatten, poke a hole with a floured finger. Proof 35 min more until puffy.

Fry 170-175 C, 90 seconds a side, until deep gold. Drain on a wire rack, not paper towels. Cool briefly before glazing, or it melts off.

Glaze 1, brown butter: brown 60 g butter, whisk in 150 g icing sugar, 3 tbsp milk. Glaze 2, cocoa crunch: melt 150 g dark chocolate, 1 tbsp oil; dip, scatter crushed peanuts.

Tips: hold oil 170-175 C; cool oil soaks in grease, hot oil browns raw middles. Poke the risen dough: a slow-filling dent means it is ready. Eat same day; microwave 10 seconds next day to soften."""

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")
