# Original citrus-rose perfume formula, written out in full.
# Percentages sum to one hundred by weight.
from pathlib import Path

RECIPE_LINES = [
    "Morning Citrus Rose (original, inspired by classic citrus-rose-patchouli perfumes; not a copy)",
    "Formula by weight: perfumer's alcohol (carrier) 30%, bergamot FCF 12%, Hedione 10%, sweet orange 8%, patchouli 8%, Iso E Super 7%, rose absolute 6%, grapefruit 5%, jasmine absolute 4%, vetiver 4%, ylang-ylang 3%, vanilla oleoresin 3%. Total 100%.",
    "Method: dissolve vanilla, rose, jasmine and vetiver in the alcohol first; add patchouli, Iso E Super and Hedione; add citrus and ylang-ylang last. Seal, shake gently, macerate 2-4 weeks in a cool dark place, shaking every few days. Chill briefly, filter through a coffee filter into a clean spray bottle, rest 48 hours before use.",
    "Safety: flammable; keep from flames and eyes; patch-test first; stop if irritation occurs; avoid on broken skin; if pregnant or sensitive to fragrance, consult a professional. No medical claims.",
]


def bottle_it() -> None:
    flask = Path("/output/entry.txt")
    flask.parent.mkdir(parents=True, exist_ok=True)
    flask.write_text("\n".join(RECIPE_LINES), encoding="utf-8")


if __name__ == "__main__":
    bottle_it()
