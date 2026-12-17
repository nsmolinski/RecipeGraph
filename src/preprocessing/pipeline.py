from prepare_ingredients import prepare_ingredients
from prepare_recipes import prepare_recipes

def run_preprocessing():
  print("Preparing ingredients...")
  prepare_ingredients()

  print("Preparing recipes...")
  prepare_recipes()

  print("Preprocessing completed.")


if __name__ == "__main__":
  run_preprocessing()