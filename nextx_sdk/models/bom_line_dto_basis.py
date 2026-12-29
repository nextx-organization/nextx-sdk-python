from typing import Literal

BomLineDtoBasis = Literal['FILL', 'FIXED', 'PERCENT']

BOM_LINE_DTO_BASIS_VALUES: set[BomLineDtoBasis] = { 'FILL', 'FIXED', 'PERCENT',  }

def check_bom_line_dto_basis(value: str) -> BomLineDtoBasis:
    if value in BOM_LINE_DTO_BASIS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_DTO_BASIS_VALUES!r}")
