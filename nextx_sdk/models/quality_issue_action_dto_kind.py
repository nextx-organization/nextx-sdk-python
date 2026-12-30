from typing import Literal

QualityIssueActionDtoKind = Literal['CORRECTIVE', 'IMMEDIATE', 'PREVENTIVE']

QUALITY_ISSUE_ACTION_DTO_KIND_VALUES: set[QualityIssueActionDtoKind] = { 'CORRECTIVE', 'IMMEDIATE', 'PREVENTIVE',  }

def check_quality_issue_action_dto_kind(value: str) -> QualityIssueActionDtoKind:
    if value in QUALITY_ISSUE_ACTION_DTO_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_ACTION_DTO_KIND_VALUES!r}")
