import os

LINE = (
    "1) Lock identity: describe face, hair, outfit, palette, and proportions "
    "in one anchor sheet; reuse it verbatim. 2) Scene template: [action] in "
    "[setting], [shot size], [camera move], [lighting]. Change only the "
    "bracketed fields. 3) Continuity: use the same character reference images "
    "and seed where supported; start each shot from the last frame of the "
    "previous one. 4) Voice: reuse one voice ID, pace, and accent; generate "
    "dialogue first, then lip-sync to that audio. 5) QC: compare face, hair, "
    "clothes, colors, voice, and mouth timing across clips. 6) Fix drift: "
    "simplify motion, shorten shots, strengthen the reference image, and "
    "regenerate only the failing clip."
)
LIMIT = 1000


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
