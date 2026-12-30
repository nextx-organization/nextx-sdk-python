from typing import Literal

ProjectOrderDtoStatus = Literal['CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE']

PROJECT_ORDER_DTO_STATUS_VALUES: set[ProjectOrderDtoStatus] = { 'CANCELLED', 'CLOSED', 'DRAFT', 'IN_PROGRESS', 'RELEASED', 'TO_CLOSE',  }

def check_project_order_dto_status(value: str) -> ProjectOrderDtoStatus:
    if value in PROJECT_ORDER_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_ORDER_DTO_STATUS_VALUES!r}")
