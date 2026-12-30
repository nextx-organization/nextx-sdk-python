from typing import Literal

BomLineInputExplodeMode = Literal['CHILD_ORDER', 'PHANTOM']

BOM_LINE_INPUT_EXPLODE_MODE_VALUES: set[BomLineInputExplodeMode] = { 'CHILD_ORDER', 'PHANTOM',  }

def check_bom_line_input_explode_mode(value: str) -> BomLineInputExplodeMode:
    if value in BOM_LINE_INPUT_EXPLODE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_INPUT_EXPLODE_MODE_VALUES!r}")
