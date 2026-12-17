import os

# One line, at most 140 characters: the worst advice ever actually followed.
line = "'Never go to bed angry,' Mom said, so we argued till sunrise; now we're exhausted, still angry, and she has a spreadsheet of my faults."
assert len(line) <= 140
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
