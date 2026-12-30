from typing import Literal

QualityIssuesListSeverityItem = Literal['CRITICAL', 'MAJOR', 'MINOR']

QUALITY_ISSUES_LIST_SEVERITY_ITEM_VALUES: set[QualityIssuesListSeverityItem] = { 'CRITICAL', 'MAJOR', 'MINOR',  }

def check_quality_issues_list_severity_item(value: str) -> QualityIssuesListSeverityItem:
    if value in QUALITY_ISSUES_LIST_SEVERITY_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUES_LIST_SEVERITY_ITEM_VALUES!r}")
