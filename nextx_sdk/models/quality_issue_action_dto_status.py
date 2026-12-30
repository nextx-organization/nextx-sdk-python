from typing import Literal

QualityIssueActionDtoStatus = Literal['CANCELLED', 'DOING', 'DONE', 'TODO']

QUALITY_ISSUE_ACTION_DTO_STATUS_VALUES: set[QualityIssueActionDtoStatus] = { 'CANCELLED', 'DOING', 'DONE', 'TODO',  }

def check_quality_issue_action_dto_status(value: str) -> QualityIssueActionDtoStatus:
    if value in QUALITY_ISSUE_ACTION_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_ACTION_DTO_STATUS_VALUES!r}")
