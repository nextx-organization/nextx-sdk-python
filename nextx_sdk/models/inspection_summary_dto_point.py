from typing import Literal

InspectionSummaryDtoPoint = Literal['CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC']

INSPECTION_SUMMARY_DTO_POINT_VALUES: set[InspectionSummaryDtoPoint] = { 'CUSTOMER_RETURN', 'FINISHED_GOODS', 'FIRST_PIECE', 'INCOMING', 'OPERATION', 'PERIODIC',  }

def check_inspection_summary_dto_point(value: str) -> InspectionSummaryDtoPoint:
    if value in INSPECTION_SUMMARY_DTO_POINT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_SUMMARY_DTO_POINT_VALUES!r}")
