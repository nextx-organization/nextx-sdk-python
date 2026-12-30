from typing import Literal

InspectionPlanDtoPoint = Literal['CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC']

INSPECTION_PLAN_DTO_POINT_VALUES: set[InspectionPlanDtoPoint] = { 'CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC',  }

def check_inspection_plan_dto_point(value: str) -> InspectionPlanDtoPoint:
    if value in INSPECTION_PLAN_DTO_POINT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_PLAN_DTO_POINT_VALUES!r}")
