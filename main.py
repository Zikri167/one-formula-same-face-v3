"""Write one reusable image formula that keeps a single face intact.

Two locked blocks do the work: a measured description of the face and a
fixed style-and-light specification. Both are pasted word for word into
every render; only the named scene slots change. Three example scenes
show the same woman under the same light, and a reject checklist catches
likeness drift, palette creep and texture problems before acceptance.
"""

import os

FORMULA = """SAME FACE: locks verbatim; edit {slots} only.
FACE Ines,36: long oval, pointed chin; grey-green eyes 1.1 eye-widths apart, left lower, right 5% narrower; straight brows, scar splits left; nose tip bent left; thin lip, tooth gap; pale-olive skin, pores, 3-mole triangle on right jaw; black bob to jaw, centre part, white streak. Never younger.
STYLE+LIGHT: matte gouache, paper grain; ochre/rust/sage/cream/charcoal only; warm key left 40°, fill 1/3, amber rim right; medium contrast, 4300K, no blue/gloss.
TEMPLATE [FACE]+[STYLE]+{SCENE:bakery}{POSE:arms folded}{WARDROBE:rust coat}{CAMERA:50mm waist-up}{NEGATIVE:extra moles, plastic skin}. Recast: swap FACE block, keep all else.
SCENES (always scar, moles, tooth gap, left key, palette): 1 bakery, rust coat; 2 night ferry, sage scarf, streak visible; 3 greenhouse, cream shirt, amber rim.
CHECK reject if: eyes 1.1 apart, asymmetric? scar/moles/tooth, no drift? age 36? key left 40°/rim right? 5 colours, no creep? matte grain? hands 5?
"""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")


if __name__ == "__main__":
    main()
