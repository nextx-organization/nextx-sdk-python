from typing import Literal

QualityIssueSummaryDtoSeverity = Literal['CRITICAL', 'MAJOR', 'MINOR']

QUALITY_ISSUE_SUMMARY_DTO_SEVERITY_VALUES: set[QualityIssueSummaryDtoSeverity] = { 'CRITICAL', 'MAJOR', 'MINOR',  }

def check_quality_issue_summary_dto_severity(value: str) -> QualityIssueSummaryDtoSeverity:
    if value in QUALITY_ISSUE_SUMMARY_DTO_SEVERITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_SUMMARY_DTO_SEVERITY_VALUES!r}")
