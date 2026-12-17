"""Midnight pantry rescue: crisp chickpeas over crusted chilli-garlic rice."""

from pathlib import Path

RECIPE_CARD = """Midnight Chilli-Garlic Chickpea Rice (1 hungry cook, 12 minutes)
Pantry: 200 g cooked rice (or 90 g dry), 240 g tinned chickpeas drained, 1 egg, 2 tbsp oil, 3 garlic cloves sliced, 1 tsp chilli flakes, 1 tsp smoked paprika, 1/2 tsp cumin, 1 tbsp soy sauce, 1 tsp vinegar, 1/2 tsp sugar, pinch of salt.
1. Pat the chickpeas very dry. Fry in 1 tbsp oil over medium-high heat 5 minutes, shaking once, until crisp at the edges. Season with paprika, cumin and salt; tip onto a plate.
2. Same pan, remaining oil: garlic and chilli 30 seconds until fragrant, not brown. Add rice, spread flat, leave 2 minutes for a crust, then stir-fry 1 minute.
3. Push rice aside, crack in the egg, scramble 30 seconds, fold through. Add soy, vinegar and sugar; toss 30 seconds.
4. Return chickpeas, toss once, eat straight from the pan.
Pro tip: dry chickpeas plus an undisturbed rice crust give crunch without deep-frying; acid last wakes up tired spices."""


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
    # Exact ratios, four steps, one pro tip: a tired cook can follow it.
    print(written, len(RECIPE_CARD), "chars: pantry rescued, no shop trip")
