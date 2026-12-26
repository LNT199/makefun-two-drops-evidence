"""Print the coffee machine note and save it when the output path is writable."""

from pathlib import Path

entry = "Mark, two drops at 6:40 again — Tuesday, Friday, today — so I labelled the pot 'Mark's — do not refill' and put it in the fridge as evidence. Kindly brew the next one."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
