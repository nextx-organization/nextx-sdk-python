from typing import Literal

ProductionOrderSummaryDtoPriority = Literal['HIGH', 'LOW', 'MEDIUM']

PRODUCTION_ORDER_SUMMARY_DTO_PRIORITY_VALUES: set[ProductionOrderSummaryDtoPriority] = { 'HIGH', 'LOW', 'MEDIUM',  }

def check_production_order_summary_dto_priority(value: str) -> ProductionOrderSummaryDtoPriority:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_PRIORITY_VALUES!r}")
