from typing import Literal

QualityIssueSummaryDtoSource = Literal['CUSTOMER', 'INTERNAL', 'SUPPLIER']

QUALITY_ISSUE_SUMMARY_DTO_SOURCE_VALUES: set[QualityIssueSummaryDtoSource] = { 'CUSTOMER', 'INTERNAL', 'SUPPLIER',  }

def check_quality_issue_summary_dto_source(value: str) -> QualityIssueSummaryDtoSource:
    if value in QUALITY_ISSUE_SUMMARY_DTO_SOURCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_SUMMARY_DTO_SOURCE_VALUES!r}")
