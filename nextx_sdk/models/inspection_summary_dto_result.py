from typing import Literal

InspectionSummaryDtoResult = Literal['DOWNGRADED', 'FAILED', 'PASSED']

INSPECTION_SUMMARY_DTO_RESULT_VALUES: set[InspectionSummaryDtoResult] = { 'DOWNGRADED', 'FAILED', 'PASSED',  }

def check_inspection_summary_dto_result(value: str) -> InspectionSummaryDtoResult:
    if value in INSPECTION_SUMMARY_DTO_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_SUMMARY_DTO_RESULT_VALUES!r}")
