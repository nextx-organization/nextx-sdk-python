from typing import Literal

QualityIssueStepLogStep = Literal['CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE']

QUALITY_ISSUE_STEP_LOG_STEP_VALUES: set[QualityIssueStepLogStep] = { 'CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE',  }

def check_quality_issue_step_log_step(value: str) -> QualityIssueStepLogStep:
    if value in QUALITY_ISSUE_STEP_LOG_STEP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_STEP_LOG_STEP_VALUES!r}")
