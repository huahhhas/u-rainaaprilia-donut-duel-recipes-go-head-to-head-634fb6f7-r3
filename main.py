"""Salted miso-caramel custard brioche donuts - Donut Duel R3 entry."""
import os

ENTRY = """Salted Miso-Caramel Custard Brioche Donuts
Crackling caramel, pillowy brioche, cool custard. Makes 8.
Dough: 250g bread flour, 30g sugar, 5g yeast, 4g salt, 120ml milk at 40C (warm on wrist), 1 egg + 1 yolk. Knead 5 min, add 60g soft butter, knead 8 min until glossy, stretching thin without tearing. Cover 1 hr until doubled; poke springs back slowly.
Custard: heat 250ml milk to steaming. Whisk 3 yolks, 40g sugar, 20g cornstarch; whisk milk in slowly, cook whisking 2 min until spoon-coating; finger line holds. Off heat: 15g white miso, 10g butter, 1 tsp vanilla. Chill 2 hrs.
Shape 8 balls (62g), cover 30 min until puffy. Fry in 1L oil at 170C (spoon tip bubbles steadily), 3 at a time, 90 sec/side until deep gold, light; drain.
Glaze: melt 100g sugar to amber, about 170C, toasty not burnt. Off heat whisk in 30g butter, 60ml warm cream, 12g white miso, pinch salt. Dip tops, add 2 tbsp toasted sesame. Pipe cold custard in side until heavy; rest 5 min, eat crackling."""


def validate(text):
    """Gate check: entry must be 1-1000 ASCII characters."""
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    text.encode("ascii")  # raises if any non-ASCII character sneaks in
    assert "\n" in text, "entry should carry a title line plus the recipe"
    return text


def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
