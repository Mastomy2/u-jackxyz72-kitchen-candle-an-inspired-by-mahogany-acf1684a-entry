"""Kitchen Candle: original inspired-by Mahogany Teakwood recipe.

Writes one DIY scented-candle recipe (<=1000 characters) to
/output/entry.txt. Deterministic, no network, no dependencies.
Built only from the public notes: rich mahogany, black teakwood,
dark oak and frosted lavender.
"""
import os

# Fragrance oils in grams, heaviest note first: the two woods that
# name the scent carry the blend, dark oak deepens it, and frosted
# lavender stays a cool top accent so it never turns soapy.
OILS = [
    ("rich mahogany fragrance oil", 7),
    ("black teakwood fragrance oil", 6),
    ("dark oak fragrance oil", 4),
    ("frosted lavender fragrance oil", 3),
]
WAX_G = 200          # soy wax flakes
JAR_ML = 250         # heatproof jar the 220 g fill suits
WICK = "CD-12 cotton wick"


def build_recipe():
    fragrance_g = sum(g for _, g in OILS)
    total_g = WAX_G + fragrance_g
    load_pct = fragrance_g * 100 // WAX_G
    assert (fragrance_g, total_g, load_pct) == (20, 220, 10)
    oils = ", ".join(f"{name} {g}g" for name, g in OILS)
    lines = [
        "Mahogany Teakwood Kitchen Candle: my original inspired-by blend "
        "from Bath & Body Works' public notes, not its formula.",
        f"One {total_g}g candle, {JAR_ML}ml jar. Weigh soy wax flakes "
        f"{WAX_G}g and {oils} ({fragrance_g}g fragrance, {load_pct}% load). "
        f"Stick 1 {WICK} dead-centre in the jar first.",
        "1. Melt wax in a jug set in simmering water (double boiler, "
        "never direct heat) to 75C, stirring until fully clear.",
        "2. Off heat, cool to 60C, add all four oils, stir slowly "
        "2 minutes so fragrance binds instead of burning off.",
        "3. At 55C pour slowly into the warmed jar; peg the wick "
        "centred across the rim and tap the jar to release bubbles.",
        "4. Cool undisturbed 24 hours, trim wick to 5mm, lid on, cure "
        "10 days cool and dark; first burn 2-3 hours to a full melt pool.",
        "Burn safely: never leave it lit unattended, trim the wick to "
        "5mm before every burn, and stop using it with 1cm of wax left.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text)
    print(f"chars={len(text)} wrote={path}")


if __name__ == "__main__":
    main()
