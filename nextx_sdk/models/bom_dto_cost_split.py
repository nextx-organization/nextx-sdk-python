from typing import Literal

BomDtoCostSplit = Literal['PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT']

BOM_DTO_COST_SPLIT_VALUES: set[BomDtoCostSplit] = { 'PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT',  }

def check_bom_dto_cost_split(value: str) -> BomDtoCostSplit:
    if value in BOM_DTO_COST_SPLIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_DTO_COST_SPLIT_VALUES!r}")
