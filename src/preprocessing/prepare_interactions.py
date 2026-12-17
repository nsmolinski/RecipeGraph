from utils import DATA, read_rows, write_rows
from pathlib import Path

FIELDS = ["user_id", "recipe_id", "rating"]

def prepare_interactions(data: Path = DATA) -> None:
  user_ids = set()
  recipe_ids = set()
  edge_count = 0

  output = data / "PP_interactions.csv"

  with write_rows(output, FIELDS) as writer:
    for row in read_rows(data / "RAW_interactions.csv"):
      if int(row["rating"]) == 0:
        continue

      user_ids.add(row["user_id"])
      recipe_ids.add(row["recipe_id"])
      edge_count += 1
      
      writer.writerow(row)

  vertex_count = len(user_ids) + len(recipe_ids)

  print(
    f"{output.name}: {len(user_ids)} users, "
    f"{len(recipe_ids)} recipes, "
    f"{vertex_count} vertices, {edge_count} edges"
  )


if __name__ == "__main__":
  prepare_interactions()