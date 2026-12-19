import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from builders.recipe_graph_builder import build_recipe_graph
from preprocessing.utils import write_rows

from time import perf_counter
import random

RESULTS = Path(__file__).resolve().parent / "results"

FIELDS = [
  "ingredient_count",
  "k",
  "candidates",
  "coverage_threshold",
  "avg_coverage",
  "avg_missing",
  "execution_time_ms"
]

def coverage_experiment():
  RESULTS.mkdir(exist_ok=True)
  rng = random.Random(42)
  graph = build_recipe_graph()
  popular_ingredients = sorted(
    graph.ingredient_to_recipes,
    key=lambda ingredient_id: len(
      graph.get_ingredient_recipes(ingredient_id)
    ),
    reverse=True
  )[:200]

  selected = rng.sample(popular_ingredients, 30)

  with write_rows(RESULTS / "coverage.csv", FIELDS) as writer:
    
    for size in [1, 2, 3, 5, 10, 15, 20, 30]:
      selected_ingredients = set(selected[:size])

      print(f"========== {size} INGREDIENTS ==========")

      for k in [10, 50, 100, 250, 500, 1000]:
        start = perf_counter()

        recipes = graph.get_top_recipes_by_coverage(
          selected_ingredients, k
        )

        elapsed_time = perf_counter() - start

        if not recipes:
          print(f"TOP {k}: No matching recipes")
          continue

        avg_coverage = sum(recipes.values()) / len(recipes)

        avg_missing = sum(
          len(graph.get_recipe_ingredients(recipe_id) - selected_ingredients)
          for recipe_id in recipes
        ) / len(recipes)
        coverage_threshold = min(recipes.values())
        execution_time_ms = elapsed_time * 1000

        print(f"TOP {k}")
        print(f"  Candidates: {len(recipes)}")
        print(f"  Coverage threshold: {coverage_threshold:.2%}")
        print(f"  Average coverage: {avg_coverage:.2%}")
        print(f"  Average missing ingredients: {avg_missing:.2f}")
        print(f"  Execution time: {execution_time_ms:.2f} ms")
        print()

        writer.writerow({
          "ingredient_count": size,
          "k": k,
          "candidates": len(recipes),
          "coverage_threshold": f"{min(recipes.values()):.2%}",
          "avg_coverage": f"{avg_coverage:.2%}",
          "avg_missing": round(avg_missing, 2),
          "execution_time_ms": round(elapsed_time * 1000, 2)
        })

  print(f"Results saved to {RESULTS / 'coverage.csv'}")


if __name__ == "__main__":
  coverage_experiment()