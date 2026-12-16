"""Write the Kitchen Bleu perfume recipe to /output/entry.txt."""
import os

# (note, grams) grouped as top / heart / base; oils total 4.50 g.
OILS = [
    ("lemon", 0.70), ("mint", 0.25),
    ("grapefruit", 0.80), ("ginger", 0.55),
    ("cedarwood", 1.00), ("sandalwood", 0.75), ("incense", 0.45),
]
ALCOHOL_G = 25.50
TOTAL_G = 30.00

ENTRY = """Kitchen Bleu Perfume (inspired by Bleu de Chanel) - 30.00 g
Bright citrus over dry woods; 4.50 g skin-safe oils (15%), 0.01 g scale.
Top: lemon 0.70 g, mint 0.25 g
Heart: grapefruit 0.80 g, ginger 0.55 g
Base: cedarwood 1.00 g, sandalwood 0.75 g, incense 0.45 g
Perfumer's alcohol (96% ethanol): 25.50 g
1. Tare a clean glass bottle. Weigh in base, heart, then top oils; swirl.
2. Add the alcohol, cap, shake 30 seconds.
3. Macerate 14 days, cool and dark, shaking daily for the first week.
4. Pour into a spray bottle, leaving sediment behind. Label, date, store cool and dark.
Patch test first: dab a little on your inner arm, wait 24 hours, and do not wear it if it stings, itches or reddens. Check each oil's IFRA/allergen sheet; avoid broken skin, eyes, flames and sun on sprayed skin."""


def check() -> None:
    oils = round(sum(g for _, g in OILS), 2)
    assert oils == 4.50, oils
    assert round(oils + ALCOHOL_G, 2) == TOTAL_G
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    for note, grams in OILS:
        assert f"{note} {grams:.2f} g" in ENTRY, note


def main() -> None:
    check()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
