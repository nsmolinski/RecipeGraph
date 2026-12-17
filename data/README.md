# Dataset

The dataset comes from [Food.com Recipes and User Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions).

## Setup

1. Download `RAW_interactions.csv` and `RAW_recipes.csv` from Kaggle.
2. Place them in the `data/` directory.
3. Run the preprocessing pipeline from the project root:

   ```bash
   python src/preprocessing/pipeline.py
   ```

## Files

| File                   | Description                                                                     |
| ---------------------- | ------------------------------------------------------------------------------- |
| `RAW_ingredients.csv`  | Modified CSV version of the original `ingr_map.pkl`, included in the repository |
| `RAW_interactions.csv` | Original user interactions dataset                                              |
| `RAW_recipes.csv`      | Original recipe dataset                                                         |
| `PP_ingredients.csv`   | Normalized ingredient mapping with separate IDs for gluten-free variants        |
| `PP_interactions.csv`  | User interactions with zero ratings excluded                                    |
| `PP_recipes.csv`       | Preprocessed recipes with ingredient IDs                                        |

## Ingredient Mapping

`RAW_ingredients.csv` was created by converting the original `ingr_map.pkl` to CSV and applying the following corrections:

- Correcting ingredient name typos.
- Unifying ingredient IDs for identical normalized names.

`PP_ingredients.csv`, `PP_interactions.csv` and `PP_recipes.csv` are generated automatically by the preprocessing pipeline.
