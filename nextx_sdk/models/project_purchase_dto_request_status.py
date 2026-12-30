from typing import Literal

ProjectPurchaseDtoRequestStatus = Literal['APPROVED', 'CANCELLED', 'NEW', 'ORDERED', 'RECEIVED', 'REJECTED', 'SUBMITTED']

PROJECT_PURCHASE_DTO_REQUEST_STATUS_VALUES: set[ProjectPurchaseDtoRequestStatus] = { 'APPROVED', 'CANCELLED', 'NEW', 'ORDERED', 'RECEIVED', 'REJECTED', 'SUBMITTED',  }

def check_project_purchase_dto_request_status(value: str) -> ProjectPurchaseDtoRequestStatus:
    if value in PROJECT_PURCHASE_DTO_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_PURCHASE_DTO_REQUEST_STATUS_VALUES!r}")
