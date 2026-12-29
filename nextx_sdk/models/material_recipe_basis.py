from typing import Literal

MaterialRecipeBasis = Literal['FILL', 'FIXED', 'PERCENT']

MATERIAL_RECIPE_BASIS_VALUES: set[MaterialRecipeBasis] = { 'FILL', 'FIXED', 'PERCENT',  }

def check_material_recipe_basis(value: str) -> MaterialRecipeBasis:
    if value in MATERIAL_RECIPE_BASIS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MATERIAL_RECIPE_BASIS_VALUES!r}")
