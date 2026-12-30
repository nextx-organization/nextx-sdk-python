from typing import Literal

InspectionPlanSpecPoint = Literal['CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC']

INSPECTION_PLAN_SPEC_POINT_VALUES: set[InspectionPlanSpecPoint] = { 'CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC',  }

def check_inspection_plan_spec_point(value: str) -> InspectionPlanSpecPoint:
    if value in INSPECTION_PLAN_SPEC_POINT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_PLAN_SPEC_POINT_VALUES!r}")
