from typing import Literal

CaddieDtoLevel = Literal['Junior', 'Master', 'Senior']

CADDIE_DTO_LEVEL_VALUES: set[CaddieDtoLevel] = { 'Junior', 'Master', 'Senior',  }

def check_caddie_dto_level(value: str) -> CaddieDtoLevel:
    if value in CADDIE_DTO_LEVEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CADDIE_DTO_LEVEL_VALUES!r}")
