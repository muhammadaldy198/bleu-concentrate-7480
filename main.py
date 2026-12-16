import os

ENTRY = """Bleu kitchen perfume, 100g.
Top 5g: lemon 4g, mint 1g. Heart 6g: grapefruit 4g, ginger 2g. Base 7g: cedarwood 3g, sandalwood 2g, incense 2g.
Oils 18g + perfumer's alcohol 82g (not rubbing) = 100g.
Concentrate first: jar on scale, zero after each oil; base, heart, top; lid, swirl. Rest oils alone 7 days, dark cupboard, shake daily.
Day 7: pour alcohol in slowly, three goes, swirl between pours to stay clear. Dark cupboard 7 more days, shake every other day.
Day 14: spray paper: lemon-mint, grapefruit-ginger at 1 hour, cedar-incense next morning. Sharp or faint? Rest 3 days, retest; add nothing, the 100g stays exact. Balanced? Filter only if cloudy; store cool, dark, capped.
Patch test: 1 drop of this diluted perfume inside the elbow, 24 hours; wash off, skip it, if itchy or red.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
