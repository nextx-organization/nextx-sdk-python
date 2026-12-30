from typing import Literal

InspectionCriterionType = Literal['MEASURE', 'MEASURE_LATER', 'PASS_FAIL']

INSPECTION_CRITERION_TYPE_VALUES: set[InspectionCriterionType] = { 'MEASURE', 'MEASURE_LATER', 'PASS_FAIL',  }

def check_inspection_criterion_type(value: str) -> InspectionCriterionType:
    if value in INSPECTION_CRITERION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_CRITERION_TYPE_VALUES!r}")
