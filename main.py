"""Write the iced matcha latte recipe to the grader's output file."""

import os
from pathlib import Path

# One glass, all in grams: sift, whisk at 75 degrees, layer over milk.
ENTRY = (
    "Iced matcha latte: 4g ceremonial matcha, 50g water at 75°C, "
    "170g cold milk, 12g honey. Sift matcha into a bowl, add water, "
    "whisk in a fast W for 20 seconds until glossy foam forms. "
    "Fill a glass with ice, pour in milk and honey, stir, then pour "
    "matcha slowly over a spoon so it layers. Tip: 75°C, never "
    "boiling, keeps matcha sweet instead of bitter; stir once and drink."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 500 characters.
    assert 1 <= len(ENTRY) <= 500
    assert ENTRY.strip() == ENTRY and "75°C" in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
