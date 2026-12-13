#!/usr/bin/env python3
"""Writes an original inspired-by homemade perfume recipe to entry.txt."""
import os

RECIPE = """Citrus Rose at Dusk (inspired-by, 10 ml spray)

You need: a 10 ml spray bottle, funnel, 8 ml perfumer's
alcohol (or 190-proof vodka), and fragrance oils.

Top: 12 drops sweet orange, 8 bergamot.
Heart: 10 rose, 6 jasmine, 4 lychee fragrance oil.
Base: 6 patchouli, 3 vetiver, 4 vanilla, 4 white musk oil.

1. Add base oils to the bottle first, then heart, then top,
   swirling gently after each layer.
2. Pour in the alcohol slowly, cap, and shake 20 seconds.
3. Rest in a dark cupboard 7 days, shaking once daily; the
   citrus softens and the rose blooms.
4. Test on a wrist. Too sharp? Add 2 drops vanilla. Too
   sweet? Add 2 bergamot. Rest 2 more days.

Spray lightly: bright orange opening, rosy jasmine heart,
warm patchouli-musk dry-down.
"""

def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
