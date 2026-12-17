"""Midnight pantry rescue: crisp chickpeas, crusted rice, acid last."""
from pathlib import Path
CARD='Midnight Chilli-Garlic Chickpea Rice (1 hungry cook, 12 minutes)\nPantry: 200 g cooked rice (or 90 g dry), 240 g tinned chickpeas drained, 1 egg, 2 tbsp oil, 3 garlic cloves sliced, 1 tsp chilli flakes, 1 tsp smoked paprika, 1/2 tsp cumin, 1 tbsp soy sauce, 1 tsp vinegar, 1/2 tsp sugar, pinch of salt.\n1. Pat the chickpeas very dry. Fry in 1 tbsp oil over medium-high heat 5 minutes, shaking once, until crisp at the edges. Season with paprika, cumin and salt; tip onto a plate.\n2. Same pan, remaining oil: garlic and chilli 30 seconds until fragrant, not brown. Add rice, spread flat, leave 2 minutes for a crust, then stir-fry 1 minute.\n3. Push rice aside, crack in the egg, scramble 30 seconds, fold through. Add soy, vinegar and sugar; toss 30 seconds.\n4. Return chickpeas, toss once, eat straight from the pan.\nPro tip: dry chickpeas plus an undisturbed rice crust give crunch without deep-frying; acid last wakes up tired spices.'
def main():
    assert 600<=len(CARD)<=950,len(CARD)
    out=Path("/output")
    try: out.mkdir(parents=True,exist_ok=True)
    except OSError: out=Path("output"); out.mkdir(exist_ok=True)
    (out/"entry.txt").write_text(CARD+"\n",encoding="utf-8")
    print(len(CARD),"chars")
if __name__=="__main__": main()
