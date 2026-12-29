from typing import Literal

OfficeCreateTaskRequestWorkloadUnit = Literal['day', 'hour', 'point']

OFFICE_CREATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES: set[OfficeCreateTaskRequestWorkloadUnit] = { 'day', 'hour', 'point',  }

def check_office_create_task_request_workload_unit(value: str) -> OfficeCreateTaskRequestWorkloadUnit:
    if value in OFFICE_CREATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OFFICE_CREATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES!r}")
