from typing import Literal

ProductionOrdersListKind = Literal['DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL']

PRODUCTION_ORDERS_LIST_KIND_VALUES: set[ProductionOrdersListKind] = { 'DISASSEMBLY', 'NORMAL', 'REPAIR', 'REWORK', 'TRIAL',  }

def check_production_orders_list_kind(value: str) -> ProductionOrdersListKind:
    if value in PRODUCTION_ORDERS_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDERS_LIST_KIND_VALUES!r}")
