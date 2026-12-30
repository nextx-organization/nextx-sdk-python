from typing import Literal

ProductionOrderSummaryDtoSource = Literal['KANBAN', 'LINE', 'MANUAL', 'MRP', 'PLAN', 'PROJECT', 'SALES_ORDER']

PRODUCTION_ORDER_SUMMARY_DTO_SOURCE_VALUES: set[ProductionOrderSummaryDtoSource] = { 'KANBAN', 'LINE', 'MANUAL', 'MRP', 'PLAN', 'PROJECT', 'SALES_ORDER',  }

def check_production_order_summary_dto_source(value: str) -> ProductionOrderSummaryDtoSource:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_SOURCE_VALUES!r}")
