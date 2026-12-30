from typing import Literal

QualityPlansListPoint = Literal['CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC']

QUALITY_PLANS_LIST_POINT_VALUES: set[QualityPlansListPoint] = { 'CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC',  }

def check_quality_plans_list_point(value: str) -> QualityPlansListPoint:
    if value in QUALITY_PLANS_LIST_POINT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {QUALITY_PLANS_LIST_POINT_VALUES!r}")
