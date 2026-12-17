"""Write one midnight pantry rescue recipe card to entry.txt."""

import os

CARD = """Smoky Tomato-Chickpea Skillet (15 min, serves 2)
Need: 2 tbsp olive oil, 1 onion sliced, 2 garlic cloves sliced, 1 tsp smoked paprika, 1/2 tsp cumin, 400g canned tomatoes, 240g drained chickpeas, 1/2 tsp sugar, 3/4 tsp salt, 2 eggs, 1 tsp vinegar/lemon, bread or rice.
1. Medium heat, oil shimmering: onion + 1/4 tsp salt, 5 min, soft with gold edges.
2. Garlic, paprika, cumin: 30 sec, brick-red and fragrant, not brown.
3. Tomatoes, chickpeas, sugar, rest of salt. Simmer uncovered 7 min until a spoon trail holds 2 seconds.
4. Two wells, crack in eggs, lid on, low 4 min: whites set, yolks wobble. Rest off heat 1 min.
5. Vinegar, black pepper and a pinch of chilli flakes over top; scoop onto toast or rice.
Rescue: no eggs = extra 120g chickpeas, +2 min simmer. No smoked paprika = 1 tsp paprika + pinch chilli. White beans swap 1:1.
Pro tip: crush 30g chickpeas to paste before step 3; it thickens the sauce so it clings, not pools.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
