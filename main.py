import os

ENTRY = """Pear Praline EDP inspired by La Vie Est Belle (original, public notes only), 30.00g
Fragrance oils, 0.01g scale. Top: blackcurrant 0.48g, pear 0.60g. Heart: iris 0.84g, jasmine 0.54g, orange blossom 0.51g. Base: praline 0.90g, vanilla 0.72g, patchouli 0.36g, tonka bean 0.45g. Perfumer's alcohol 24.60g. Total 30.00g (18% oils).
1) In a glass bottle, weigh base, heart, then top; swirl 30 seconds per layer. 2) Add alcohol slowly, cap, shake 1 minute until clear. 3) Label date; macerate cool/dark 28 days, shake every 3 days for 2 weeks, then leave still. Smell on paper days 7/14/28: juicy pear-blackcurrant, powdery iris-jasmine, warm praline-vanilla, earthy patchouli. Stay within each supplier's skin-use limit.
Patch test: dab on inner forearm, wait 24 hours; do not wear if skin reacts."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
