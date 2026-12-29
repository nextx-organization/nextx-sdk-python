from typing import Literal

BomSummaryDtoStatus = Literal['ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT']

BOM_SUMMARY_DTO_STATUS_VALUES: set[BomSummaryDtoStatus] = { 'ACTIVE', 'ARCHIVED', 'CONFIGURED', 'DRAFT',  }

def check_bom_summary_dto_status(value: str) -> BomSummaryDtoStatus:
    if value in BOM_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {BOM_SUMMARY_DTO_STATUS_VALUES!r}")
