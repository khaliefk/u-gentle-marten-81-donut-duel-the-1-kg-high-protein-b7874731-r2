#!/usr/bin/env python3
"""Write the donut recipe entry to /output/entry.txt."""

RECIPE = """Golden Milk Donuts (1 kg high-protein flour)

Dough: 1 kg high-protein flour, 14 g instant yeast, 120 g sugar, 4 eggs (200 g), 420 ml warm milk (38 C), 90 g butter, 12 g salt, 2 tsp vanilla.

Mix flour, yeast and sugar. Add eggs, milk and vanilla, knead 12 min until smooth. Work in butter and salt, knead 5 min more until it passes the windowpane test.

Proof 60 min covered in a warm spot until doubled. Divide into 24 balls of 65 g, roll smooth, flatten, poke a hole with a floured finger. Proof 35 min more until puffy.

Fry at 170-175 C, 90 seconds a side, until deep gold. Drain on a wire rack, never paper towels.

Glaze 1, brown butter: brown 60 g butter, whisk with 150 g icing sugar and 3 tbsp milk. Glaze 2, cocoa crunch: melt 150 g dark chocolate with 1 tbsp oil, dip, scatter crushed peanuts.

Tips: hold oil at 170-175 C; too cool soaks up grease, too hot browns raw middles. Fry three at a time. Eat the same day, or warm 10 seconds to bring back the soft crumb."""

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} chars)")
