import os

ENTRY = "Please cover your fish, wipe your splatters, and never make the next person's coffee taste like your revenge."

assert len(ENTRY) <= 160
assert "\n" not in ENTRY

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")

print(ENTRY)
