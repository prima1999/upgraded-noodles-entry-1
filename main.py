"""One pack, one seriously upgraded bowl: Gochujang Peanut Noodles with Lime, printed exactly."""
# Recipe text must stay inside the 1 to 1000 character gate.
MAX_RECIPE_CHARS = 1000

RECIPE = """Gochujang Peanut Noodles with Lime
1 pack spicy noodles, 450ml water, 1 tbsp gochujang, 1 tbsp peanut butter, 1 tsp soy sauce, 1 tsp honey, 1 egg, 60g chicken, 40g cucumber ribbons, 1 lime, 1 spring onion, 1 tsp sesame seeds.
Boil 450ml water, add the egg, cook 6 minutes, cool in cold water, peel and halve.
Whisk gochujang, peanut butter, honey, soy sauce and 3 tbsp hot water into a paste.
Cook the noodles for 3 minutes, drain, keeping 80ml water.
Toss the noodles in the paste with the hot water on low heat for 1 minute until glossy.
Fold in the chicken, squeeze over half the lime, top with cucumber, egg, spring onion and seeds.
Variation 1: swap chicken for 60g pan-fried tofu and add 1 tsp rice vinegar.
Variation 2: swap cucumber for 40g grated carrot and add a pinch of chilli flakes.
Tip 1: loosen the paste with hot water first, or it clumps.
Tip 2: lime goes on last so its sharpness cuts the richness.
Tip 3: keep the noodles slightly firm, as the hot sauce keeps softening them."""

if not 1 <= len(RECIPE) <= MAX_RECIPE_CHARS:
    raise SystemExit("recipe length out of range")

print(RECIPE, end="\n")
