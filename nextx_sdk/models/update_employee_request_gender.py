from typing import Literal

UpdateEmployeeRequestGender = Literal['FEMALE', 'MALE', 'OTHER']

UPDATE_EMPLOYEE_REQUEST_GENDER_VALUES: set[UpdateEmployeeRequestGender] = { 'FEMALE', 'MALE', 'OTHER',  }

def check_update_employee_request_gender(value: str) -> UpdateEmployeeRequestGender:
    if value in UPDATE_EMPLOYEE_REQUEST_GENDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_EMPLOYEE_REQUEST_GENDER_VALUES!r}")
