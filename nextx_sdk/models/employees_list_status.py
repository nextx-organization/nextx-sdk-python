from typing import Literal

EmployeesListStatus = Literal['ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE']

EMPLOYEES_LIST_STATUS_VALUES: set[EmployeesListStatus] = { 'ACTIVE', 'PROBATION', 'TERMINATED', 'TRAINEE',  }

def check_employees_list_status(value: str) -> EmployeesListStatus:
    if value in EMPLOYEES_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMPLOYEES_LIST_STATUS_VALUES!r}")
