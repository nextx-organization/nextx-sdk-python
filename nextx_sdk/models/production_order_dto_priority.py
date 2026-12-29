from typing import Literal

ProductionOrderDtoPriority = Literal['HIGH', 'LOW', 'MEDIUM']

PRODUCTION_ORDER_DTO_PRIORITY_VALUES: set[ProductionOrderDtoPriority] = { 'HIGH', 'LOW', 'MEDIUM',  }

def check_production_order_dto_priority(value: str) -> ProductionOrderDtoPriority:
    if value in PRODUCTION_ORDER_DTO_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_PRIORITY_VALUES!r}")
