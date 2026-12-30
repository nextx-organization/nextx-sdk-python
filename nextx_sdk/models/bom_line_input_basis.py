from typing import Literal

BomLineInputBasis = Literal['FILL', 'FIXED', 'PERCENT']

BOM_LINE_INPUT_BASIS_VALUES: set[BomLineInputBasis] = { 'FILL', 'FIXED', 'PERCENT',  }

def check_bom_line_input_basis(value: str) -> BomLineInputBasis:
    if value in BOM_LINE_INPUT_BASIS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_INPUT_BASIS_VALUES!r}")
