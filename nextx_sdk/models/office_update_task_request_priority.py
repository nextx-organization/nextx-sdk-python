from typing import Literal

OfficeUpdateTaskRequestPriority = Literal['high', 'low', 'normal']

OFFICE_UPDATE_TASK_REQUEST_PRIORITY_VALUES: set[OfficeUpdateTaskRequestPriority] = { 'high', 'low', 'normal',  }

def check_office_update_task_request_priority(value: str) -> OfficeUpdateTaskRequestPriority:
    if value in OFFICE_UPDATE_TASK_REQUEST_PRIORITY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OFFICE_UPDATE_TASK_REQUEST_PRIORITY_VALUES!r}")
