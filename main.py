import os
LINE = 'BTC closes Friday, Dec 18 at $51,240 as shorts cover into thin holiday liquidity above the $48,218 high; dead on a close below $47,369.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
