from typing import Literal

BomDtoStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

BOM_DTO_STATUS_VALUES: set[BomDtoStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_bom_dto_status(value: str) -> BomDtoStatus:
    if value in BOM_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_DTO_STATUS_VALUES!r}")
