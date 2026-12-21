"""Write a kitchen-perfumery recipe inspired by Carolina Herrera Good Girl.

The recipe uses only the seven public notes named in the brief:
almond, coffee, tuberose, jasmine sambac, tonka bean, cacao and vanilla.
Perfumer's alcohol is the carrier, not a scent note.
"""

import os

ENTRY = """Good Girl, Inspired — Kitchen Perfumery (50.0g, 20% concentrate, 7 notes, 4-week cure)
Inspired by Carolina Herrera Good Girl; only its public notes below. Carrier (not a note): perfumer's alcohol 40.0g (80%).
Weigh cosmetic-grade fragrance oils/absolutes: almond 1.2g (2.4%), coffee 0.8g (1.6%), tuberose 2.4g (4.8%), jasmine sambac 2.0g (4.0%), tonka bean 1.4g (2.8%), cacao 0.8g (1.6%), vanilla 1.4g (2.8%). Total 50.0g. Follow each supplier/IFRA maximum; scale that ingredient down if lower.
1) On a 0.1g-or-better scale in clean glass, add almond, then tuberose+jasmine sambac (bright floral heart), coffee+cacao (warm middle), tonka+vanilla (sweet base); stir 1 minute. 2) Add alcohol slowly, stir, funnel into amber spray bottle; label/date. 3) Macerate 4 weeks dark/cool, shake daily week 1, then weekly; optional chill 24h, paper-filter, rest 48h.
Safety: patch-test inner elbow 24-48h; stop/wash if irritated. Flammable: away from flame/heat/eyes/children; never ingest."""


def main():
    """Create the output directory and write the recipe entry."""
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
