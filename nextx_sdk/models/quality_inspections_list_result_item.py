from typing import Literal

QualityInspectionsListResultItem = Literal['DOWNGRADED', 'FAILED', 'PASSED']

QUALITY_INSPECTIONS_LIST_RESULT_ITEM_VALUES: set[QualityInspectionsListResultItem] = { 'DOWNGRADED', 'FAILED', 'PASSED',  }

def check_quality_inspections_list_result_item(value: str) -> QualityInspectionsListResultItem:
    if value in QUALITY_INSPECTIONS_LIST_RESULT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_INSPECTIONS_LIST_RESULT_ITEM_VALUES!r}")
