#!/usr/bin/env python3
"""Entry for 'The Seriously Upgraded Fried Rice Recipe' (make.fun).

Writes the full recipe to /output/entry.txt.
"""
import os

RECIPE = """XO LAP CHEONG FRIED RICE

Sauce: 1 tbsp XO sauce, 1 tbsp light soy, 1 tsp dark soy, 1 tsp Shaoxing, 1/2 tsp sugar, pinch white pepper. Protein: 80 g lap cheong; 100 g shrimp. Veg: 100 g corn, spring onions. Egg: 2, beaten. Spice: 1 tsp chilli oil, 1 tsp ginger, 2 garlic cloves.

1. 300 g day-old rice, chilled; loosen by hand. 2. Wok smoking, high heat, 1 tbsp oil; lap cheong 1 min, shrimp 1 min, set aside. 3. Eggs 30 sec, soft curds, remove. 4. Garlic, ginger, chilli oil 20 sec; corn 1 min until charred. 5. Rice in, press flat, 2 min untouched to crisp; toss, sauce around the edge, 1 min. 6. Return all, spring onions, toss 30 sec, rest 1 min.

Variations: (a) chicken thigh, paprika, instead of shrimp; (b) vegetarian: smoked tofu, edamame, extra XO.

Tips: (1) Cold day-old rice only - fresh rice steams, never fries. (2) Wok hot, rice in one thin layer, don't stir 2 min - that sear is wok hei. (3) Sauce around the edge, never on the rice - it caramelises, grains stay separate."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote /output/entry.txt ({len(RECIPE)} chars)")

if __name__ == "__main__":
    main()
