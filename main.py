"""Kitchen Perfumery: inspired-by Black Opium recipe entry.

Writes one beginner DIY perfume recipe (grams, steps, maceration,
patch-test safety) to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINES = [
    "BLACK OPIUM-INSPIRED KITCHEN PERFUME, one 30 g bottle (original interpretation, not the proprietary formula).",
    "Top: pink pepper oil 0.3 g, pear accord 0.4 g, mandarin oil 0.4 g.",
    "Heart: coffee absolute 1.2 g, jasmine absolute 0.6 g, orange blossom absolute 0.5 g, bitter almond accord 0.1 g, licorice accord 0.3 g.",
    "Base: vanilla absolute 1.0 g, patchouli oil 0.4 g, cedarwood oil 0.4 g, cashmere musk accord 0.4 g.",
    "Carrier: perfumer's alcohol 24.0 g. Concentrate 6.0 g (20%), total 30.0 g.",
    "Method: weigh base into a clean glass bottle, add heart, then top; swirl, add alcohol last, cap at once.",
    "Macerate sealed in the dark 14 days, shaking once daily; rest 48 hours, then decant into a spray bottle.",
    "Scent: dark coffee and vanilla over white flowers, bright pear-pepper opening, warm musky dry-down.",
    "Safety: patch-test a drop on the inner elbow, wait 24 h; stop if irritation appears. Flammable: keep from flames and eyes, never ingest, keep from children and pets.",
]


def build_entry() -> str:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
