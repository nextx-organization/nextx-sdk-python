from typing import Literal

ProductionOrderDtoStatus = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

PRODUCTION_ORDER_DTO_STATUS_VALUES: set[ProductionOrderDtoStatus] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_production_order_dto_status(value: str) -> ProductionOrderDtoStatus:
    if value in PRODUCTION_ORDER_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PRODUCTION_ORDER_DTO_STATUS_VALUES!r}")
