from typing import Literal

UpdateBomRequestCostSplit = Literal['PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT']

UPDATE_BOM_REQUEST_COST_SPLIT_VALUES: set[UpdateBomRequestCostSplit] = { 'PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT',  }

def check_update_bom_request_cost_split(value: str) -> UpdateBomRequestCostSplit:
    if value in UPDATE_BOM_REQUEST_COST_SPLIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_BOM_REQUEST_COST_SPLIT_VALUES!r}")
