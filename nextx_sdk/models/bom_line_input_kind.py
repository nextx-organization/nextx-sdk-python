from typing import Literal

BomLineInputKind = Literal['NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK']

BOM_LINE_INPUT_KIND_VALUES: set[BomLineInputKind] = { 'NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK',  }

def check_bom_line_input_kind(value: str) -> BomLineInputKind:
    if value in BOM_LINE_INPUT_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_INPUT_KIND_VALUES!r}")
