import os

LINE = "Two stars. He loots my corpse for pocket change, then complains I'm encumbered."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
