from typing import Literal

OfficeCreateTaskRequestPriority = Literal['high', 'low', 'normal']

OFFICE_CREATE_TASK_REQUEST_PRIORITY_VALUES: set[OfficeCreateTaskRequestPriority] = { 'high', 'low', 'normal',  }

def check_office_create_task_request_priority(value: str) -> OfficeCreateTaskRequestPriority:
    if value in OFFICE_CREATE_TASK_REQUEST_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OFFICE_CREATE_TASK_REQUEST_PRIORITY_VALUES!r}")
