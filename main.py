import os
LINE = 'Two stars: a $14 focus candle, a meditation app unopened since March, and nine years carrying his unstamped loyalty card. Service was fine. He will return Friday; he always does.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
