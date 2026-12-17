"""Midnight pantry rescue: peanut-chilli noodles, silk from noodle water."""

from pathlib import Path

RECIPE_CARD = """Midnight Peanut-Chilli Noodles (1 hungry cook, 10 minutes)
Pantry: 100 g spaghetti or any noodles, 40 g peanut butter, 15 g soy sauce, 10 g vinegar, 8 g sugar, 5 g chilli crisp or flakes, 10 g oil, 2 garlic cloves, 80 g frozen peas or sweetcorn, 1 egg (optional).
1. Boil noodles in salted water until just tender, about 8 minutes; add peas for the last 2. Save 120 g hot noodle water, then drain.
2. In the warm bowl, whisk peanut butter, soy, vinegar, sugar and chilli with 80 g noodle water until glossy and pourable; add more water a spoon at a time if thick.
3. Sizzle sliced garlic in oil 30 seconds until golden at the edges. Tip noodles and peas into the sauce, pour garlic oil over, toss 30 seconds until every strand shines. Fry the egg in the same pan and lay it on top.
Pro tip: starchy noodle water turns peanut butter into silk instead of glue; a splash of vinegar keeps the rich sauce bright at 2 a.m."""


def rescue():
    """Write the card where the judge reads it, checking its length."""
    assert 600 <= len(RECIPE_CARD) <= 950, len(RECIPE_CARD)
    counter = Path("/output")
    try:
        counter.mkdir(parents=True, exist_ok=True)
    except OSError:
        counter = Path("output")
        counter.mkdir(exist_ok=True)
    card_path = counter / "entry.txt"
    card_path.write_text(RECIPE_CARD + "\n", encoding="utf-8")
    return card_path


if __name__ == "__main__":
    written = rescue()
    # Exact ratios, three steps, one pro tip: silk sauce, no shop trip.
    print(written, len(RECIPE_CARD), "chars: pantry rescued, no shop trip")
