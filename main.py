import os
LINE = "Third night on your sister's tiramisu: 'just leveling it,' you mumble, spoon in hand. Blame the dog at breakfast — I stay lit so the flat corner has a witness."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
