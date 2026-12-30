from typing import Literal

TrainingEnrollmentsByEmployeeGetStatus = Literal['COMPLETED', 'DROPPED', 'ENROLLED', 'IN_PROGRESS']

TRAINING_ENROLLMENTS_BY_EMPLOYEE_GET_STATUS_VALUES: set[TrainingEnrollmentsByEmployeeGetStatus] = { 'COMPLETED', 'DROPPED', 'ENROLLED', 'IN_PROGRESS',  }

def check_training_enrollments_by_employee_get_status(value: str) -> TrainingEnrollmentsByEmployeeGetStatus:
    if value in TRAINING_ENROLLMENTS_BY_EMPLOYEE_GET_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TRAINING_ENROLLMENTS_BY_EMPLOYEE_GET_STATUS_VALUES!r}")
