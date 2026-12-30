from typing import Literal

UsageDecisionDtoStatus = Literal['CANCELLED', 'CONFIRMED', 'FAILED', 'PENDING_APPROVAL', 'PENDING_STOCK', 'REJECTED', 'VOIDING']

USAGE_DECISION_DTO_STATUS_VALUES: set[UsageDecisionDtoStatus] = { 'CANCELLED', 'CONFIRMED', 'FAILED', 'PENDING_APPROVAL', 'PENDING_STOCK', 'REJECTED', 'VOIDING',  }

def check_usage_decision_dto_status(value: str) -> UsageDecisionDtoStatus:
    if value in USAGE_DECISION_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {USAGE_DECISION_DTO_STATUS_VALUES!r}")
