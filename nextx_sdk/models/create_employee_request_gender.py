from typing import Literal

CreateEmployeeRequestGender = Literal['FEMALE', 'MALE', 'OTHER']

CREATE_EMPLOYEE_REQUEST_GENDER_VALUES: set[CreateEmployeeRequestGender] = { 'FEMALE', 'MALE', 'OTHER',  }

def check_create_employee_request_gender(value: str) -> CreateEmployeeRequestGender:
    if value in CREATE_EMPLOYEE_REQUEST_GENDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_EMPLOYEE_REQUEST_GENDER_VALUES!r}")
