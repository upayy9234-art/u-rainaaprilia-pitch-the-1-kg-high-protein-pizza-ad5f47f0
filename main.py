"""Write the fixed pitch for the 1 kg high-protein pizza entry."""

from pathlib import Path


ENTRY_TEXT = (
    "Bake this 1 kg high-protein pizza tonight: 280 g yogurt dough "
    "(130 g self-raising flour, 20 g vital wheat gluten, 130 g 0% Greek "
    "yogurt), 100 g garlicky passata, 140 g mozzarella, 40 g Parmesan, "
    "260 g cooked chicken breast, 80 g turkey pepperoni and 100 g "
    "peppers, mushrooms and onion. Dough brings ~40 g protein, chicken "
    "80 g, cheese 48 g and pepperoni 16 g: about 188 g total, or 24 g "
    "per eighth. It eats like pizza—blistered chewy crust, bright sauce, "
    "molten cheese, juicy chicken and crisp-edged pepperoni. Stretch it "
    "on a hot tray, load it, bake in your hottest oven for 10–12 minutes."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY_TEXT) <= 600:
        raise ValueError("entry text must contain 1 to 600 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
