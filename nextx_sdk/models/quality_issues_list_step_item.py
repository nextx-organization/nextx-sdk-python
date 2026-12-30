from typing import Literal

QualityIssuesListStepItem = Literal['CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE']

QUALITY_ISSUES_LIST_STEP_ITEM_VALUES: set[QualityIssuesListStepItem] = { 'CANCELLED', 'CLOSED', 'CONTAINMENT', 'CORRECTION', 'EFFECTIVENESS', 'RECORDED', 'ROOT_CAUSE',  }

def check_quality_issues_list_step_item(value: str) -> QualityIssuesListStepItem:
    if value in QUALITY_ISSUES_LIST_STEP_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUES_LIST_STEP_ITEM_VALUES!r}")
