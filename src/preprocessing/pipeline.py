from prepare_ingredients import prepare_ingredients
from prepare_recipes import prepare_recipes
from prepare_interactions import prepare_interactions

def run_preprocessing():
  print("Preparing ingredients...")
  prepare_ingredients()

  print("Preparing recipes...")
  prepare_recipes()

  print("Preparing interactions...")
  prepare_interactions()
  
  print("Preprocessing completed.")


if __name__ == "__main__":
  run_preprocessing()