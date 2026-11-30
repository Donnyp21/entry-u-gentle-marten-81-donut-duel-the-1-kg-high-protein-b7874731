"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe to /output/entry.txt, built on exactly
1 kg of high-protein flour. The amounts are checked for internal
consistency: 480 ml milk + 100 g eggs = 580 g liquid on 1000 g flour (58%
hydration) plus 80 g butter (8%), yeast 1.1% and salt 1.2% — all workable
proportions for a strong flour. Total dough is 1803 g, which divides into
24 donuts of 75 g each. Proofing (60 min first rise, 30 min second rise)
and frying (175C, 90 seconds per side) are realistic and consistent
throughout, including in the tips.
"""

import os

RECIPE = """1kg High-Protein Donuts (makes ~24)
Flour 1000g high-protein, instant yeast 11g, sugar 120g, salt 12g, 2 eggs (100g), warm milk 480ml (38C), butter 80g softened.
Mix flour, yeast, sugar, salt. Add eggs and milk; knead 8 min. Add butter; knead 7 min until smooth and stretchy. Rest 10 min, covered.
Proof 60 min warm, covered, until doubled. Roll 1.5cm thick, cut rings with a floured cutter, proof 30 min until puffy.
Fry in 5cm oil at 175C, 90 sec per side until deep golden. Drain on a rack.
Toppings: 1) Vanilla glaze: 150g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip the tops of warm donuts. 2) Cinnamon sugar: 100g sugar, 2 tsp cinnamon; toss warm donuts until coated.
Tips: 1) Keep oil at 175C with a thermometer; cooler oil makes greasy donuts, hotter oil burns the outside raw inside. 2) Do not over-proof the second rise past 30 min or they collapse in the oil. 3) Fry 3-4 at a time and drain on a rack, not paper, so they stay crisp and soft inside."""

# The gate allows 1 to 1000 characters; fail loudly instead of submitting invalid.
MAX_CHARS = 1000
assert 1 <= len(RECIPE) <= MAX_CHARS, f"recipe is {len(RECIPE)} characters, cap is {MAX_CHARS}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
