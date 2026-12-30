from typing import Literal

BomLineDtoExplodeMode = Literal['CHILD_ORDER', 'PHANTOM']

BOM_LINE_DTO_EXPLODE_MODE_VALUES: set[BomLineDtoExplodeMode] = { 'CHILD_ORDER', 'PHANTOM',  }

def check_bom_line_dto_explode_mode(value: str) -> BomLineDtoExplodeMode:
    if value in BOM_LINE_DTO_EXPLODE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_DTO_EXPLODE_MODE_VALUES!r}")
