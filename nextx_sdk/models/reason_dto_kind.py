from typing import Literal

ReasonDtoKind = Literal['DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT']

REASON_DTO_KIND_VALUES: set[ReasonDtoKind] = { 'DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT',  }

def check_reason_dto_kind(value: str) -> ReasonDtoKind:
    if value in REASON_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REASON_DTO_KIND_VALUES!r}")
