from typing import Literal

ReasonsListKind = Literal['DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT']

REASONS_LIST_KIND_VALUES: set[ReasonsListKind] = { 'DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT',  }

def check_reasons_list_kind(value: str) -> ReasonsListKind:
    if value in REASONS_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REASONS_LIST_KIND_VALUES!r}")
