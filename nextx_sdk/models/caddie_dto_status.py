from typing import Literal

CaddieDtoStatus = Literal['Active', 'Inactive']

CADDIE_DTO_STATUS_VALUES: set[CaddieDtoStatus] = { 'Active', 'Inactive',  }

def check_caddie_dto_status(value: str) -> CaddieDtoStatus:
    if value in CADDIE_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CADDIE_DTO_STATUS_VALUES!r}")
