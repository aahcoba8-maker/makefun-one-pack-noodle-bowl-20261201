"""One Pack, One Seriously Upgraded Bowl — make.fun entry.

Writes a single complete instant-noodle upgrade recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (or ./entry.txt when unset).
Stdlib only. The recipe text is the whole entry.
"""

import os

RECIPE = (
    "BLACK-GARLIC CHILLI-CRISP NOODLES — one pack, 12 min.\n"
    "BROTH: 1 pack noodles + seasoning, 500 ml water, 1 tbsp soy "
    "sauce, 1 tsp black garlic paste, 1 tsp rice vinegar, 1 tsp sesame oil.\n"
    "PROTEIN: 100 g chicken thigh, sliced.\n"
    "VEG: 1 small pak choi, 2 spring onions, 50 g mushrooms, sliced.\n"
    "EGG: 1 egg, 6.5 min, iced.\n"
    "TOPPINGS: 1 tbsp chilli crisp, 1 tsp sesame, 1 tbsp fried shallots.\n"
    "STEPS: 1. Boil water on high; egg in 6.5 min, ice, peel, halve. "
    "2. Simmer chicken 3 min on medium. 3. Add noodles + seasoning; cook "
    "2.5 min on med-high. 4. Stir in soy, black garlic paste, mushrooms; "
    "1 min. 5. Bowl up; add veg, sesame oil, vinegar; top with egg, chilli "
    "crisp, sesame, shallots.\n"
    "VARIATIONS: 1. Veggie: 100 g tofu + 50 g more mushrooms, skip chicken. "
    "2. Sour-hot: half a lime + 1 tsp extra chilli crisp.\n"
    "TIPS: 1. Noodles 30 sec under pack time, finished in hot broth off heat "
    "— never soggy. 2. Acid last, off heat, to stay bright. "
    "3. The jammy 6.5-min yolk thickens the broth, no cream needed."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
