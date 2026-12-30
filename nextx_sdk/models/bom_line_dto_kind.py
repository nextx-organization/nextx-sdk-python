from typing import Literal

BomLineDtoKind = Literal['NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK']

BOM_LINE_DTO_KIND_VALUES: set[BomLineDtoKind] = { 'NON_STOCK', 'PURCHASE_TO_ORDER', 'STOCK',  }

def check_bom_line_dto_kind(value: str) -> BomLineDtoKind:
    if value in BOM_LINE_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_LINE_DTO_KIND_VALUES!r}")
