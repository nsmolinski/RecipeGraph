import json
from pathlib import Path

from utils import DATA, parse_ingredients, read_rows, write_rows

FIELDS = ["id", "name", "minutes", "tags", "ingredient_ids", "n_ingredients", "steps"]


def prepare_recipes(data: Path = DATA) -> None:
  ingredient_mapping = {}
  for row in read_rows(data / "PP_ingredients.csv"):
    raw = row["raw_ingr"]
    if raw in ingredient_mapping:
      raise ValueError(f"Duplicate ingredient name: {raw}")
    ingredient_mapping[raw] = int(row["id"])

  recipe_ids = set()
  ingredient_ids = set()
  edge_count = 0

  output = data / "PP_recipes.csv"

  with write_rows(output, FIELDS) as writer:
    for row in read_rows(data / "RAW_recipes.csv"):
      recipe_id = row["id"]

      if not recipe_id or recipe_id in recipe_ids:
        raise ValueError(f"Invalid recipe ID: {recipe_id}")

      recipe_ids.add(recipe_id)
      ingredient_names = parse_ingredients(row)

      try:
        recipe_ingredient_ids = sorted({
          ingredient_mapping[name] for name in ingredient_names
        })
      except KeyError as error:
        raise ValueError(f"Recipe {recipe_id}: missing ingredient {error}") from error

      row["ingredient_ids"] = json.dumps(recipe_ingredient_ids)
      row["n_ingredients"] = len(recipe_ingredient_ids)

      ingredient_ids.update(recipe_ingredient_ids)
      edge_count += len(recipe_ingredient_ids)

      writer.writerow(row)

  vertex_count = len(recipe_ids) + len(ingredient_ids)

  print(
    f"{output.name}: {len(recipe_ids)} recipes, "
    f"{len(ingredient_ids)} unique ingredient IDs, "
    f"{vertex_count} vertices, {edge_count} edges"
  )


if __name__ == "__main__":
  prepare_recipes()