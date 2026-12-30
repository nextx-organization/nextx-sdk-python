from typing import Literal

InspectionSummaryDtoStatus = Literal['CANCELLED', 'DECIDED', 'OPEN', 'SKIPPED']

INSPECTION_SUMMARY_DTO_STATUS_VALUES: set[InspectionSummaryDtoStatus] = { 'CANCELLED', 'DECIDED', 'OPEN', 'SKIPPED',  }

def check_inspection_summary_dto_status(value: str) -> InspectionSummaryDtoStatus:
    if value in INSPECTION_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_SUMMARY_DTO_STATUS_VALUES!r}")
