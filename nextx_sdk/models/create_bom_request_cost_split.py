from typing import Literal

CreateBomRequestCostSplit = Literal['PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT']

CREATE_BOM_REQUEST_COST_SPLIT_VALUES: set[CreateBomRequestCostSplit] = { 'PERCENT', 'RECOVERY_VALUE', 'SALES_VALUE', 'WEIGHT',  }

def check_create_bom_request_cost_split(value: str) -> CreateBomRequestCostSplit:
    if value in CREATE_BOM_REQUEST_COST_SPLIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_BOM_REQUEST_COST_SPLIT_VALUES!r}")
