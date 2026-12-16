"""Kitchen Perfumery: inspired-by Bleu de Chanel recipe in grams."""

import os
from pathlib import Path

ENTRY = """For 50 g: lemon oil 3 g, grapefruit oil 3 g, mint oil 1 g, ginger oil 1.5 g, cedarwood oil 4 g, sandalwood oil 3 g, incense oil 1.5 g, perfumer's alcohol (or 190-proof vodka) 33 g.
1. Weigh cedarwood, sandalwood and incense into a clean dark glass bottle; swirl 1 minute.
2. Add ginger and grapefruit, then lemon and mint; swirl again.
3. Pour in alcohol, cap tightly, shake 30 seconds.
4. Macerate in a cool dark cupboard 14 days, shaking once daily for the first 7 days; rest 2 days before use.
Safety: patch-test 1 drop on inner elbow, wait 24 hours, and stop if it itches or reddens."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
