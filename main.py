import os

ENTRY_TEXT = """Sunrise Rose - a Coco Mademoiselle-inspired perfume (30 ml)
An original beginner blend, not the commercial formula: bright Sicilian orange and bergamot on top, a May rose, jasmine and lychee heart, and a soft patchouli, vetiver, vanilla and white musk base.

You need
- 30 ml amber glass spray bottle, small glass beaker or shot glass, 1 ml syringe or pipettes, mini funnel and a label
- 22.4 ml perfumer's alcohol (or 190-proof grain alcohol) and 1 ml distilled water
- The cosmetic-grade oils below. Use bergapten-free (FCF) bergamot, and never exceed any supplier's skin-safe maximum for an oil.

The blend (6.6 ml concentrate)
Base: white musk fragrance oil 1.2 ml; vanilla 0.9 ml; patchouli 0.6 ml; vetiver 0.3 ml.
Heart: May rose (or perfumery-diluted rose absolute) 0.9 ml; jasmine 0.6 ml; lychee fragrance oil 0.6 ml in total (0.4 ml now, 0.2 ml kept back).
Top: bergamot FCF 0.9 ml; Sicilian (sweet) orange 0.6 ml.

Method
1. Add the base oils to the glass, then the heart oils (only 0.4 ml of the lychee), then the top oils. Swirl for 30 seconds, cover, and rest 48 hours in the dark so the patchouli and musk can anchor the florals before alcohol thins them.
2. Stir in the alcohol, then the distilled water. Funnel into the bottle, cap it, and label it with the name and date.
3. Macerate 14 days in a cool, dark cupboard, shaking gently once a day for the first week. On day 7, add the kept-back 0.2 ml of lychee oil: this late lychee lift is my twist, restoring the juicy fruit note that alcohol mutes, without making the perfume sugary.
4. Test on paper on days 7 and 14. You should smell orange-bergamot sparkle first, then rose and jasmine brightened by lychee, and finally clean white musk and vanilla over earthy patchouli and vetiver.

Make it yours next batch
Too earthy: cut patchouli to 0.4 ml and add 0.2 ml more white musk. Too sweet: cut vanilla to 0.7 ml and raise bergamot to 1.1 ml. Change only one thing at a time and write it on the label.

Safety
Patch-test on the inner elbow and wait 24 hours; stop if it irritates. Keep away from eyes, broken skin, children and flames, and do not ingest. Alcohol perfume is flammable until dry on skin."""


NOTES = [
    "sicilian orange",
    "bergamot",
    "may rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
]

HEADINGS = ["You need", "The blend", "Method", "Safety"]


def validate(text):
    if text != text.strip():
        raise ValueError("text has leading or trailing whitespace")
    if "30 ml" not in text:
        raise ValueError("missing total size '30 ml'")
    lowered = text.lower()
    missing = [note for note in NOTES if note not in lowered]
    if missing:
        raise ValueError("missing note words: " + ", ".join(missing))
    missing_headings = [h for h in HEADINGS if h not in text]
    if missing_headings:
        raise ValueError("missing headings: " + ", ".join(missing_headings))
    return True


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    validate(ENTRY_TEXT)
    assert 1200 <= len(ENTRY_TEXT) <= 4000
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print("wrote", path, len(ENTRY_TEXT), "chars")


if __name__ == "__main__":
    main()
