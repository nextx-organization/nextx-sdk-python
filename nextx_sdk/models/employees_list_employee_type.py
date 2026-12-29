from typing import Literal

EmployeesListEmployeeType = Literal['EMPLOYEE', 'WORKER']

EMPLOYEES_LIST_EMPLOYEE_TYPE_VALUES: set[EmployeesListEmployeeType] = { 'EMPLOYEE', 'WORKER',  }

def check_employees_list_employee_type(value: str) -> EmployeesListEmployeeType:
    if value in EMPLOYEES_LIST_EMPLOYEE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EMPLOYEES_LIST_EMPLOYEE_TYPE_VALUES!r}")
