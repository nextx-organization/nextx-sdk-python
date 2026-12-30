from typing import Literal

QualityIssuesListSourceItem = Literal['CUSTOMER', 'INTERNAL', 'SUPPLIER']

QUALITY_ISSUES_LIST_SOURCE_ITEM_VALUES: set[QualityIssuesListSourceItem] = { 'CUSTOMER', 'INTERNAL', 'SUPPLIER',  }

def check_quality_issues_list_source_item(value: str) -> QualityIssuesListSourceItem:
    if value in QUALITY_ISSUES_LIST_SOURCE_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_ISSUES_LIST_SOURCE_ITEM_VALUES!r}")
