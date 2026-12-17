# Dataset

The dataset comes from [Food.com Recipes and User Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions).

## Setup

1. Download `RAW_recipes.csv` from Kaggle.
2. Place it in the `data/` directory.
3. Run the preprocessing pipeline from the project root:

   ```bash
   python src/preprocessing/pipeline.py
   ```

## Files

| File                  | Description                                                                     |
| --------------------- | ------------------------------------------------------------------------------- |
| `RAW_ingredients.csv` | Modified CSV version of the original `ingr_map.pkl`, included in the repository |
| `RAW_recipes.csv`     | Original recipe dataset                                                         |
| `PP_ingredients.csv`  | Preprocessed ingredient mapping                                                 |
| `PP_recipes.csv`      | Preprocessed recipes with ingredient IDs                                        |

## Ingredient Mapping

`RAW_ingredients.csv` was created by converting the original `ingr_map.pkl` to CSV and applying the following corrections:

- Correcting ingredient name typos.
- Unifying ingredient IDs for identical normalized names.

Both `PP_ingredients.csv` and `PP_recipes.csv` are generated automatically by the preprocessing pipeline.
