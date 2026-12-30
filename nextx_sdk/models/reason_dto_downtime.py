from typing import Literal

ReasonDtoDowntime = Literal['BREAKDOWN', 'OTHER', 'PLANNED']

REASON_DTO_DOWNTIME_VALUES: set[ReasonDtoDowntime] = { 'BREAKDOWN', 'OTHER', 'PLANNED',  }

def check_reason_dto_downtime(value: str) -> ReasonDtoDowntime:
    if value in REASON_DTO_DOWNTIME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REASON_DTO_DOWNTIME_VALUES!r}")
