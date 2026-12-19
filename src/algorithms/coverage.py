def ingredients_coverage(selected_ingredients: set[int], recipe_ingredients: set[int]):
  ingredients_intersection = recipe_ingredients & selected_ingredients
  return len(ingredients_intersection) / len(recipe_ingredients)