#!/usr/bin/env python3
"""Write the DIY Baccarat Rouge 540 home recipe to entry.txt.

Stdlib only. No arguments. Writes one UTF-8 text to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) and exits 0.
"""
import os
from pathlib import Path

RECIPE = """Baccarat Rouge 540 at Home — DIY EDP, 10 mL at 20%

You need: saffron threads, jasmine absolute, amberwood oil, ambergris accord, fir balsam, cedarwood oil, sugar-cane absolute, ambroxan 10%, low-atranol oakmoss absolute, perfumer's alcohol, a 10 mL amber spray bottle and droppers. Oils from a perfumery supplier; saffron from a spice shop.

First steep ~10 saffron threads in 1 mL alcohol overnight. Then blend 40 drops (~2 mL) of concentrate, base to top: fir balsam 5, cedarwood 6, ambroxan 3, oakmoss 2, sugar cane 3, amberwood 7, ambergris accord 4, jasmine 6, saffron infusion 4 — those 4 are the infusion, counted once in the 40.

Macerate the concentrate 4 weeks in a cool, dark place, swirling once a week. Dilute: 2 mL concentrate + 8 mL alcohol = 10 mL at 20%. Rest 48 hours; filter if cloudy.

Wear 2–3 sprays on wrists and neck; never rub. Patch-test first — oakmoss is kept low on purpose. Store upright away from heat and sun. Keeps ~12 months; rounder after a month."""


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
