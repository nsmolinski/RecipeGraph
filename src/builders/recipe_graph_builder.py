from graphs.recipe_graph import RecipeGraph
from preprocessing.utils import read_rows, DATA

import json

def build_recipe_graph():
  graph = RecipeGraph()

  for row in read_rows(DATA / "PP_recipes.csv"):
    recipe_id = int(row["id"])
    ingredient_ids = json.loads(row["ingredient_ids"])
    for ingredient_id in ingredient_ids:
      graph.add_ingredient_edge(recipe_id, ingredient_id)
      
  for row in read_rows(DATA / "PP_interactions.csv"):
    recipe_id = int(row["recipe_id"])
    user_id = int(row["user_id"])
    rating = int(row["rating"])
    graph.add_rating_edge(recipe_id, user_id, rating)

  print(f"Vertex count: {graph.get_vertex_count()}")
  print(f"Edge count: {graph.get_edge_count()}")

  return graph