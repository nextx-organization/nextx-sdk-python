from typing import Literal

RoutingSummaryDtoStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

ROUTING_SUMMARY_DTO_STATUS_VALUES: set[RoutingSummaryDtoStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_routing_summary_dto_status(value: str) -> RoutingSummaryDtoStatus:
    if value in ROUTING_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROUTING_SUMMARY_DTO_STATUS_VALUES!r}")
