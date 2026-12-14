import os

line = (
    "I kept polishing the easy parts because "
    "the hard part scared me a little."
)

assert 1 <= len(line) <= 280 and "\n" not in line
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
