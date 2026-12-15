"""Entry for make.fun bounty: One Formula, Same Face by @fusu888.

Writes the exact entry text to entry.txt in $MAKEFUN_OUTPUT_DIR
(or ./output when the variable is unset).
"""

import os
from pathlib import Path

ENTRY = """LOCKED FACE: paste verbatim; swap [brackets].
USE: [NAME] in [SCENE/ACTION/COSTUME], same face, 34 Korean: square jaw, soft chin, high flat cheekbones, straight low brows, hooded almond eyes, left crease deeper, mole 4mm below left eye corner, short philtrum, full lower lip, blunt jaw-length black bob, centre part, silver streak, left temple. STYLE: matte gouache, dry-brush grain, flat shadow; palette: ink #1A1A1E, bone #E8DCC8, vermilion #C73E2E, teal #2E6B6B, ochre #C98F2E. LIGHT: 3200K warm key camera-left 45°, shadows right; 5600K cool rim right jaw; 3:1, catchlight 10 o'clock. NEGATIVE: morph/filter/extra mole/new colour/photo skin. Seed fixed; face .85/style .7.
MINA ×3 +template: 1 vermilion raincoat, teal night-market steam, cup. 2 ochre jacket, bone library, top-shelf reach. 3 fencing whites, mask lifted, haze.
CHECK: mole/streak left? square jaw/straight brows? ≤5 colours? key left warm, rim right cool? grain, no photo skin? 2+ fails: face +.05, cut scene words."""


def main() -> None:
    assert len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, limit is 1000"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
