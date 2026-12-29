from typing import Literal

CreateEmployeeRequestStatus = Literal['ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE']

CREATE_EMPLOYEE_REQUEST_STATUS_VALUES: set[CreateEmployeeRequestStatus] = { 'ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE',  }

def check_create_employee_request_status(value: str) -> CreateEmployeeRequestStatus:
    if value in CREATE_EMPLOYEE_REQUEST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EMPLOYEE_REQUEST_STATUS_VALUES!r}")
