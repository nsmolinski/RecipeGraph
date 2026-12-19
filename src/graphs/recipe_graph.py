from algorithms.coverage import ingredients_coverage

import heapq

class RecipeGraph:
  def __init__(self):
    self.recipe_to_ingredients = {}
    self.ingredient_to_recipes = {}
    self.recipe_to_users = {}
    self.user_to_recipes = {}

  def add_ingredient_edge(self, recipe_id: int, ingredient_id: int):
    if recipe_id not in self.recipe_to_ingredients:
      self.recipe_to_ingredients[recipe_id] = set()
    self.recipe_to_ingredients[recipe_id].add(ingredient_id)

    if ingredient_id not in self.ingredient_to_recipes:
      self.ingredient_to_recipes[ingredient_id] = set()
    self.ingredient_to_recipes[ingredient_id].add(recipe_id)

  def add_rating_edge(self, recipe_id: int, user_id: int, rating: int):
    if recipe_id not in self.recipe_to_users:
      self.recipe_to_users[recipe_id] = {}
    self.recipe_to_users[recipe_id][user_id] = rating

    if user_id not in self.user_to_recipes:
      self.user_to_recipes[user_id] = {}
    self.user_to_recipes[user_id][recipe_id] = rating

  def get_recipe_ingredients(self, recipe_id: int):
    return self.recipe_to_ingredients[recipe_id]

  def get_ingredient_recipes(self, ingredient_id: int):
    return self.ingredient_to_recipes[ingredient_id]

  def get_recipe_users(self, recipe_id: int):
    return self.recipe_to_users.get(recipe_id, {})

  def get_user_recipes(self, user_id: int):
    return self.user_to_recipes[user_id]

  def get_vertex_count(self):
    return (
      len(self.recipe_to_ingredients.keys() | self.recipe_to_users.keys())
      + len(self.ingredient_to_recipes)
      + len(self.user_to_recipes)
    )

  def get_edge_count(self):
    ingredient_edges = sum(
      len(ingredients) for ingredients in self.recipe_to_ingredients.values()
    )

    rating_edges = sum(
      len(users) for users in self.recipe_to_users.values()
    )

    return ingredient_edges + rating_edges

  def get_top_recipes_by_coverage(self, selected_ingredients: set[int], k: int = 50):
    coverage_scores = {}

    if k <= 0:
      return {}

    for recipe_id, recipe_ingredients in self.recipe_to_ingredients.items():
      coverage = ingredients_coverage(selected_ingredients, recipe_ingredients)

      if coverage > 0:
        coverage_scores[recipe_id] = coverage

    if not coverage_scores:
      return {}

    top_scores = heapq.nlargest(k, coverage_scores.values())
    threshold = top_scores[-1]

    return {
      recipe_id: coverage
      for recipe_id, coverage in coverage_scores.items()
      if coverage >= threshold
    }