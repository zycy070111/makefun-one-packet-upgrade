"""Craft note: ramen, treated like a tiny bistro.

The trick is contrast — cold, crunchy, acidic things landing on a
steaming bowl right before the first bite, so the packet seasoning
reads as a broth instead of a shortcut. Everything else (egg, oil,
herbs) is supporting cast; the pickle is the headline act.
"""

import os

LINE = (
    "Drain half the broth, swirl in chili crisp and a beaten egg, "
    "then crown it with pickled mustard greens — instant noodles, "
    "suddenly dressed like they own the restaurant."
)


def main() -> None:
    assert len(LINE) <= 180, f"line too long: {len(LINE)}"
    assert LINE.count(".") == 1, "must be exactly one sentence"
    assert LINE.endswith("."), "sentence must end with a period"
    assert "instant noodles" in LINE, "must name the dish being upgraded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} chars)")


if __name__ == "__main__":
    main()
