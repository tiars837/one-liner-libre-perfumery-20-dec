import os
import shutil

TEXT = """Lavender Freedom kitchen perfume (30 g), inspired by Libre's public notes.
Weigh on a 0.1 g scale - top: lavender 0.9 g, mandarin 0.7 g, blackcurrant 0.3 g, petitgrain 0.4 g; heart: lavender 0.5 g, orange blossom 0.6 g, jasmine 0.4 g; base: musk 0.3 g, vanilla 0.5 g, cedar 0.2 g, ambergris accord 0.2 g; plus perfumer's alcohol 25.0 g (oils 5.0 g).
Mix: tare a small glass, add base, heart, then top oils, swirl 30 seconds. Add alcohol away from flames, stir, funnel into a clean 30 ml spray bottle, cap, shake 10 seconds.
Macerate: label and date it; keep cool and dark 14 days, shaking gently daily for a week, then rest. Test on a paper strip first.
Patch test: dab a little inside your elbow, wait 24 hours, and do not wear it if redness or itching appears."""

def main():
    out = "/output"
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(out):
        path = os.path.join(out, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == TEXT
    assert 1 <= len(written) <= 800 and written.strip()

if __name__ == "__main__":
    main()
