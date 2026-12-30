from typing import Literal

ProductionOrdersListStatus = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

PRODUCTION_ORDERS_LIST_STATUS_VALUES: set[ProductionOrdersListStatus] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_production_orders_list_status(value: str) -> ProductionOrdersListStatus:
    if value in PRODUCTION_ORDERS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDERS_LIST_STATUS_VALUES!r}")
