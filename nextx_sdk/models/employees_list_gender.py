from typing import Literal

EmployeesListGender = Literal['FEMALE', 'MALE', 'OTHER']

EMPLOYEES_LIST_GENDER_VALUES: set[EmployeesListGender] = { 'FEMALE', 'MALE', 'OTHER',  }

def check_employees_list_gender(value: str) -> EmployeesListGender:
    if value in EMPLOYEES_LIST_GENDER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMPLOYEES_LIST_GENDER_VALUES!r}")
