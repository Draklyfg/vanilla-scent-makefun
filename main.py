import os

ENTRY = """Vanilla Coffee Room Scent (one simmer pot)
600g water, 25g whole coffee beans, 6g vanilla extract, 18g dark brown sugar, 4g cocoa powder, 3g cinnamon stick, 8g orange peel (pith trimmed), 1g fine salt.
1. Crack beans lightly with a rolling pin — cracked, not ground, so they stay sweet, not ashy.
2. Add everything except half the vanilla to a small pan. Bring just to a simmer, then hold on the lowest heat, uncovered, never boiling.
3. After 30 minutes stir in the remaining 3g vanilla; late addition keeps the top note bright. Top up with 100g hot water every 45 minutes; lasts about 3 hours.
Warm vanilla first, then roasted coffee, cocoa and a whisper of orange — a quiet hotel-lobby cafe. Room scent only: never on skin, never leave unattended."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
