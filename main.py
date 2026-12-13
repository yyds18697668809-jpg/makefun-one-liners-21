import os
LINE = 'You moved our 1:1 four times, then called my update a surprise — it sat in the doc you renamed twice and never opened. Next time, I present from your calendar.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
