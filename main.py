"""Kitchen Bleu perfume recipe writer."""
import os

FORMULA = [
    ("top", "lemon", 0.70), ("top", "mint", 0.25),
    ("heart", "grapefruit", 0.80), ("heart", "ginger", 0.55),
    ("base", "cedarwood", 1.00), ("base", "sandalwood", 0.75),
    ("base", "incense", 0.45),
]
ALCOHOL = 25.50

def build_entry():
    lines = [
        "Kitchen Bleu Perfume (inspired by Bleu de Chanel) - 30.00 g",
        "Bright citrus over dry woods; 4.50 g skin-safe oils (15%), 0.01 g scale.",
    ]
    for stage in ("top", "heart", "base"):
        parts = [f"{n} {g:.2f} g" for s, n, g in FORMULA if s == stage]
        lines.append(stage.capitalize() + ": " + ", ".join(parts))
    lines += [
        f"Perfumer's alcohol (96% ethanol): {ALCOHOL:.2f} g",
        "1. Tare a clean glass bottle. Weigh in base, heart, then top oils; swirl.",
        "2. Add the alcohol, cap, shake 30 seconds.",
        "3. Macerate 14 days, cool and dark, shaking daily for the first week.",
        "4. Pour into a spray bottle, leaving sediment behind. Label, date, store cool and dark.",
        "Patch test first: dab a little on your inner arm, wait 24 hours, and do not wear it if it stings, itches or reddens. Check each oil's IFRA/allergen sheet; avoid broken skin, eyes, flames and sun on sprayed skin.",
    ]
    return "\n".join(lines)

def stage_totals():
    totals={}
    for stage,_,grams in FORMULA:
        totals[stage]=round(totals.get(stage,0)+grams,2)
    return totals

def concentration():
    oils = round(sum(g for _, _, g in FORMULA), 2)
    return round(oils / 30.00 * 100, 1)

def audit(entry):
    assert concentration() == 15.0
    oils = round(sum(g for _, _, g in FORMULA), 2)
    assert oils == 4.50
    assert round(oils + ALCOHOL, 2) == 30.00
    assert 1 <= len(entry) <= 800
    for _, n, g in FORMULA:
        assert f"{n} {g:.2f} g" in entry

def main():
    entry = build_entry()
    audit(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")

if __name__ == "__main__":
    main()
