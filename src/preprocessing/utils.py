import ast
import csv
from contextlib import contextmanager
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"


def read_rows(path):
  csv.field_size_limit(10_000_000)
  with path.open(encoding="utf-8-sig", newline="") as file:
    yield from csv.DictReader(file)


def parse_ingredients(row):
  try:
    names = ast.literal_eval(row["ingredients"])
  except (ValueError, SyntaxError) as error:
    raise ValueError(f"Błędna lista składników przepisu {row['id']}") from error

  if not isinstance(names, list) or not names or not all(
    isinstance(name, str) and name.strip() for name in names
  ):
    raise ValueError(f"Invalid ingredients for recipe {row['id']}")
  return names


@contextmanager
def write_rows(path, fields):
  with path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(
      file,
      fieldnames=fields,
      extrasaction="ignore"
    )
    writer.writeheader()
    yield writer
