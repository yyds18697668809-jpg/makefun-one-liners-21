import os
LINE = 'Great graphics, terrible battery: needs charging nightly, leaks from the eyes at songs, and its knees now forecast rain — three stars.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
