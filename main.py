# cat-review: one-line entry for "One Line Only: Your Cat's Honest Review of You".
# Writes the line to /output/entry.txt (and prints it).
import os

LINE = "He feeds me, he cleans the box, and yet he still thinks he's the one in charge — adorable."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
