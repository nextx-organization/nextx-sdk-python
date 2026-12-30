from typing import Literal

QualityIssueDtoCauseGroup = Literal['ENVIRONMENT', 'MACHINE', 'MATERIAL', 'MEASUREMENT', 'METHOD', 'PEOPLE']

QUALITY_ISSUE_DTO_CAUSE_GROUP_VALUES: set[QualityIssueDtoCauseGroup] = { 'ENVIRONMENT', 'MACHINE', 'MATERIAL', 'MEASUREMENT', 'METHOD', 'PEOPLE',  }

def check_quality_issue_dto_cause_group(value: str) -> QualityIssueDtoCauseGroup:
    if value in QUALITY_ISSUE_DTO_CAUSE_GROUP_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUE_DTO_CAUSE_GROUP_VALUES!r}")
