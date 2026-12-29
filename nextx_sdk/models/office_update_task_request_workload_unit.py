from typing import Literal

OfficeUpdateTaskRequestWorkloadUnit = Literal['day', 'hour', 'point']

OFFICE_UPDATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES: set[OfficeUpdateTaskRequestWorkloadUnit] = { 'day', 'hour', 'point',  }

def check_office_update_task_request_workload_unit(value: str) -> OfficeUpdateTaskRequestWorkloadUnit:
    if value in OFFICE_UPDATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OFFICE_UPDATE_TASK_REQUEST_WORKLOAD_UNIT_VALUES!r}")
