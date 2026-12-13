import os
LINE = "15 ml, 20%: in a dark glass bottle add base first — patchouli 8, white musk 8, vanilla 5, vetiver 3 drops; rest 10 min (the anchor). Heart: rose 10, jasmine 6, lychee fragrance oil 4. Top: sweet orange 8, FCF bergamot 8. That is 60 drops = 3 ml; add 12 ml perfumer's alcohol, cap, shake gently. Rest 48 hours dark, shake once, then test on a strip: citrus first, rose-lychee heart, warm patchouli-musk drydown. Patch-test skin, keep from eyes/flame/sun, do not drink."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
