from typing import Literal

ProjectsListStatus = Literal['CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING']

PROJECTS_LIST_STATUS_VALUES: set[ProjectsListStatus] = { 'CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING',  }

def check_projects_list_status(value: str) -> ProjectsListStatus:
    if value in PROJECTS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECTS_LIST_STATUS_VALUES!r}")
