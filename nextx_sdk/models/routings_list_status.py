from typing import Literal

RoutingsListStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

ROUTINGS_LIST_STATUS_VALUES: set[RoutingsListStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_routings_list_status(value: str) -> RoutingsListStatus:
    if value in ROUTINGS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ROUTINGS_LIST_STATUS_VALUES!r}")
