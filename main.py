"""One pack, one seriously upgraded bowl: Black Garlic Sesame Noodles.

Prints the winning recipe to stdout, nothing else.
"""

MAX_OUTPUT_CHARS = 1000  # gate: program output must be 1-1000 chars

RECIPE = """Black Garlic Sesame Noodles
1 pack sesame noodles, 500ml water, 2 tsp black garlic paste, 1 tbsp sesame oil, 1 tsp soy sauce, 1 tsp rice vinegar, 1 egg, 60g mushrooms, 40g pak choi, 2 spring onions, 1 tbsp chilli crisp, 1 tsp sesame seeds.
Boil 500ml water, add the egg, cook 6 minutes, cool and halve.
Fry mushrooms in 1 tsp oil on high heat for 3 minutes until browned.
Cook noodles 3 minutes, add pak choi for the last minute, drain, keeping 80ml water.
Whisk black garlic paste, sesame oil, soy, vinegar and the sachet into the hot water, toss the noodles in on low heat for 1 minute.
Top with mushrooms, egg, spring onions, chilli crisp and sesame seeds.
Variation 1: swap mushrooms for 60g roast pork and add 1 tsp honey.
Variation 2: swap pak choi for 40g broccoli, cooked with the noodles.
Tip 1: brown the mushrooms hard, or they steam and taste grey.
Tip 2: whisk the paste smooth before the noodles go in.
Tip 3: add chilli crisp at the table, not in the pan, so it stays crunchy."""


def main():
    text = RECIPE.strip()
    if not 1 <= len(text) <= MAX_OUTPUT_CHARS:
        raise SystemExit("recipe length out of range")
    print(text, flush=True)


if __name__ == "__main__":
    main()
