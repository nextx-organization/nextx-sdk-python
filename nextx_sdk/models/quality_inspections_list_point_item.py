from typing import Literal

QualityInspectionsListPointItem = Literal['CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC']

QUALITY_INSPECTIONS_LIST_POINT_ITEM_VALUES: set[QualityInspectionsListPointItem] = { 'CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC',  }

def check_quality_inspections_list_point_item(value: str) -> QualityInspectionsListPointItem:
    if value in QUALITY_INSPECTIONS_LIST_POINT_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_INSPECTIONS_LIST_POINT_ITEM_VALUES!r}")
