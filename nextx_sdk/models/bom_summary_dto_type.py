from typing import Literal

BomSummaryDtoType = Literal['KIT', 'MANUFACTURE', 'SUBCONTRACT']

BOM_SUMMARY_DTO_TYPE_VALUES: set[BomSummaryDtoType] = { 'KIT', 'MANUFACTURE', 'SUBCONTRACT',  }

def check_bom_summary_dto_type(value: str) -> BomSummaryDtoType:
    if value in BOM_SUMMARY_DTO_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_SUMMARY_DTO_TYPE_VALUES!r}")
