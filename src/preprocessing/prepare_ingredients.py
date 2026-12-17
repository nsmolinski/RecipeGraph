import re
from pathlib import Path

from utils import DATA, parse_ingredients, read_rows, write_rows

GF = re.compile(r"\bgluten[- ]free\b", re.IGNORECASE)
FIELDS = ["raw_ingr", "replaced", "id", "source"]


def prepare_ingredients(data: Path = DATA) -> None:
  rows = list(read_rows(data / "RAW_ingredients.csv"))
  if not rows:
    raise ValueError("Empty ingredient dictionary")

  regular = {int(r["id"]) for r in rows if not GF.search(r["raw_ingr"])}
  marked = {int(r["id"]) for r in rows if GF.search(r["raw_ingr"])}
  next_id = max(regular | marked) + 1
  split = {}
  for original_id in sorted(regular & marked):
    split[original_id] = next_id
    next_id += 1

  mapping = {}
  for row in rows:
    raw = row["raw_ingr"]
    name = row["replaced"]
    number = int(row["id"])
    if raw in mapping:
        raise ValueError(f"Duplicate ingredient name: {raw}")
    source = "original"
    if GF.search(raw):
        number = split.get(number, number)
        if not GF.search(name):
            name = "gluten-free " + name
        source = "gf_label"
    mapping[raw] = (name, number, source)

  names = set()
  for row in read_rows(data / "RAW_recipes.csv"):
    names.update(parse_ingredients(row))

  name_to_id = {name: number for name, number, _ in mapping.values()}
  for raw in sorted(names - mapping.keys()):
    if raw in name_to_id:
      mapping[raw] = (raw, name_to_id[raw], "matched")
    else:
      mapping[raw] = (raw, next_id, "new")
      name_to_id[raw] = next_id
      next_id += 1

  by_id = {}
  for raw, (name, number, _) in mapping.items():
    label = (name, bool(GF.search(raw)))
    if by_id.setdefault(number, label) != label or name_to_id[name] != number:
      raise ValueError(f"Inconsistent mapping: {raw} (ID {number})")

  output = data / "PP_ingredients.csv"
  with write_rows(output, FIELDS) as writer:
    for raw, (name, number, source) in mapping.items():
        writer.writerow(dict(raw_ingr=raw, replaced=name, id=number, source=source))

  print(f"{output.name}: {len(mapping)} names, {len(by_id)} unique ingredient IDs")


if __name__ == "__main__":
  prepare_ingredients()