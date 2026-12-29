from typing import Literal

BomsListStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

BOMS_LIST_STATUS_VALUES: set[BomsListStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_boms_list_status(value: str) -> BomsListStatus:
    if value in BOMS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOMS_LIST_STATUS_VALUES!r}")
