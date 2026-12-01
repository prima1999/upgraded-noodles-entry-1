"""Write the chosen upgraded-noodle recipe to /output/entry.txt."""

import os

RECIPE = [
    "Gochujang Peanut Lime Noodles",
    "1 pack spicy noodles, 450ml water, 1 tbsp gochujang, 1 tbsp peanut butter, 1 tsp soy sauce, 1 tsp honey, 1 egg, 60g shredded chicken, 40g cucumber ribbons, 1 lime, 1 spring onion, 1 tsp sesame seeds.",
    "Boil 450ml water, add the egg, cook 6 minutes, cool in cold water and halve.",
    "Whisk gochujang, peanut butter, honey, soy and 3 tbsp hot water into a paste.",
    "Cook the noodles 3 minutes, drain, keeping 80ml water.",
    "Toss the noodles in the paste with the hot water on low heat 1 minute until glossy.",
    "Fold in the chicken, squeeze over half the lime, top with cucumber, egg, spring onion and sesame seeds.",
    "Variation 1: swap chicken for 60g fried tofu and add 1 tsp rice vinegar.",
    "Variation 2: swap cucumber for 40g grated carrot and add chilli flakes.",
    "Tip 1: loosen the paste with hot water first, or it clumps on the noodles.",
    "Tip 2: lime goes on last so its sharpness cuts through the richness.",
    "Tip 3: keep the noodles slightly firm, as the sauce keeps softening them.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(RECIPE) + "\n")


if __name__ == "__main__":
    main()
