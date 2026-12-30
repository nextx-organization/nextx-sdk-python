from typing import Literal

QualityStockGetStateItem = Literal['BLOCKED', 'IN_WORKSHOP', 'PENDING']

QUALITY_STOCK_GET_STATE_ITEM_VALUES: set[QualityStockGetStateItem] = { 'BLOCKED', 'IN_WORKSHOP', 'PENDING',  }

def check_quality_stock_get_state_item(value: str) -> QualityStockGetStateItem:
    if value in QUALITY_STOCK_GET_STATE_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_STOCK_GET_STATE_ITEM_VALUES!r}")
