from typing import Literal

CaddiesListStatus = Literal['Active', 'Inactive']

CADDIES_LIST_STATUS_VALUES: set[CaddiesListStatus] = { 'Active', 'Inactive',  }

def check_caddies_list_status(value: str) -> CaddiesListStatus:
    if value in CADDIES_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CADDIES_LIST_STATUS_VALUES!r}")
