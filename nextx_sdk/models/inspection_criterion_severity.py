from typing import Literal

InspectionCriterionSeverity = Literal['CRITICAL', 'MAJOR']

INSPECTION_CRITERION_SEVERITY_VALUES: set[InspectionCriterionSeverity] = { 'CRITICAL', 'MAJOR',  }

def check_inspection_criterion_severity(value: str) -> InspectionCriterionSeverity:
    if value in INSPECTION_CRITERION_SEVERITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {INSPECTION_CRITERION_SEVERITY_VALUES!r}")
