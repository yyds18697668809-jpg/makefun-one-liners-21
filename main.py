import os
LINE = 'One star. He saved 41 healing potions for a boss he never reached, then died to the tutorial fence. I respawn; he apologizes to the controller. Would not be played again.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
