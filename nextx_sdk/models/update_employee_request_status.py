from typing import Literal

UpdateEmployeeRequestStatus = Literal['ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE']

UPDATE_EMPLOYEE_REQUEST_STATUS_VALUES: set[UpdateEmployeeRequestStatus] = { 'ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE',  }

def check_update_employee_request_status(value: str) -> UpdateEmployeeRequestStatus:
    if value in UPDATE_EMPLOYEE_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_EMPLOYEE_REQUEST_STATUS_VALUES!r}")
