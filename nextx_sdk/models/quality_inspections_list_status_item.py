from typing import Literal

QualityInspectionsListStatusItem = Literal['CANCELLED', 'DECIDED', 'OPEN', 'SKIPPED']

QUALITY_INSPECTIONS_LIST_STATUS_ITEM_VALUES: set[QualityInspectionsListStatusItem] = { 'CANCELLED', 'DECIDED', 'OPEN', 'SKIPPED',  }

def check_quality_inspections_list_status_item(value: str) -> QualityInspectionsListStatusItem:
    if value in QUALITY_INSPECTIONS_LIST_STATUS_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_INSPECTIONS_LIST_STATUS_ITEM_VALUES!r}")
