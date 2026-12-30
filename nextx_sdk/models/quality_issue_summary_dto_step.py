from typing import Literal

QualityIssueSummaryDtoStep = Literal['CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE']

QUALITY_ISSUE_SUMMARY_DTO_STEP_VALUES: set[QualityIssueSummaryDtoStep] = { 'CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE',  }

def check_quality_issue_summary_dto_step(value: str) -> QualityIssueSummaryDtoStep:
    if value in QUALITY_ISSUE_SUMMARY_DTO_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_SUMMARY_DTO_STEP_VALUES!r}")
