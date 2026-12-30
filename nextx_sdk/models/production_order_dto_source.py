from typing import Literal

ProductionOrderDtoSource = Literal['KANBAN', 'LINE', 'MANUAL', 'MRP', 'PLAN', 'PROJECT', 'SALES_ORDER']

PRODUCTION_ORDER_DTO_SOURCE_VALUES: set[ProductionOrderDtoSource] = { 'KANBAN', 'LINE', 'MANUAL', 'MRP', 'PLAN', 'PROJECT', 'SALES_ORDER',  }

def check_production_order_dto_source(value: str) -> ProductionOrderDtoSource:
    if value in PRODUCTION_ORDER_DTO_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_SOURCE_VALUES!r}")
