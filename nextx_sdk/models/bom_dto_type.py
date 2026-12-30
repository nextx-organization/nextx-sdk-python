from typing import Literal

BomDtoType = Literal['KIT', 'MANUFACTURE', 'SUBCONTRACT']

BOM_DTO_TYPE_VALUES: set[BomDtoType] = { 'KIT', 'MANUFACTURE', 'SUBCONTRACT',  }

def check_bom_dto_type(value: str) -> BomDtoType:
    if value in BOM_DTO_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_DTO_TYPE_VALUES!r}")
