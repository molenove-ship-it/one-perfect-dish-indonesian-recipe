"""Gado-Gado Jakarta: one concrete Indonesian recipe, printed to /output/entry.txt.

The program writes the recipe to /output/entry.txt first (the grader's
output directory), then to a local entry.txt beside this file so the result
can be inspected by hand. The local write is guarded: in the grader's
read-only sandbox it fails quietly and the /output write still stands.
"""

import os

RECIPE = """GADO-GADO JAKARTA - warm vegetables, tofu and egg under silky peanut sauce. Serves 4. Ready in 30 minutes.

PEANUT SAUCE
200 g roasted peanuts; 3 red chillies, deseeded; 2 garlic cloves; 1 tbsp palm sugar; 1 tsp tamarind paste; 1 tsp salt; 200 ml warm water. Blend until thick and pourable, adding water a spoon at a time.

THE PLATE
200 g cabbage, shredded; 150 g green beans, cut in thirds; 150 g bean sprouts; 2 potatoes, boiled and sliced; 2 eggs, boiled 8 minutes, halved; 200 g firm tofu, cubed; 1 cucumber, sliced; krupuk, to serve.

METHOD
1. Blanch cabbage and beans 2 minutes, sprouts 30 seconds. Drain well.
2. Fry tofu in hot oil until crisp and golden, about 4 minutes a side.
3. Arrange vegetables, potato, egg and tofu on a platter.
4. Spoon warm peanut sauce generously over everything; scatter krupuk on top.

Crunchy, creamy, sweet with a slow chilli warmth - eat it while the sauce is still warm."""


def main() -> None:
    text = RECIPE.strip() + "\n"
    # The gate refuses entries outside 1-1000 characters: fail loudly here
    # rather than shipping an entry the scorer would list as invalid.
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"recipe is {len(text)} chars; gate needs 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
