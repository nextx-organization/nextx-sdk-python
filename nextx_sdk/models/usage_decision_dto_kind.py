from typing import Literal

UsageDecisionDtoKind = Literal['CONCESSION', 'RETURN_SUPPLIER', 'REWORK', 'SCRAP', 'USE']

USAGE_DECISION_DTO_KIND_VALUES: set[UsageDecisionDtoKind] = { 'CONCESSION', 'RETURN_SUPPLIER', 'REWORK', 'SCRAP', 'USE',  }

def check_usage_decision_dto_kind(value: str) -> UsageDecisionDtoKind:
    if value in USAGE_DECISION_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {USAGE_DECISION_DTO_KIND_VALUES!r}")
