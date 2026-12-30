from typing import Literal

CaddiesListLevel = Literal['Junior', 'Master', 'Senior']

CADDIES_LIST_LEVEL_VALUES: set[CaddiesListLevel] = { 'Junior', 'Master', 'Senior',  }

def check_caddies_list_level(value: str) -> CaddiesListLevel:
    if value in CADDIES_LIST_LEVEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CADDIES_LIST_LEVEL_VALUES!r}")
