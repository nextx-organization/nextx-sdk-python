from typing import Literal

ProductionOrderSummaryDtoStatus = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

PRODUCTION_ORDER_SUMMARY_DTO_STATUS_VALUES: set[ProductionOrderSummaryDtoStatus] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_production_order_summary_dto_status(value: str) -> ProductionOrderSummaryDtoStatus:
    if value in PRODUCTION_ORDER_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_SUMMARY_DTO_STATUS_VALUES!r}")
