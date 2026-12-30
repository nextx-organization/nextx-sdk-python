from typing import Literal

ProjectDtoStatus = Literal['CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING']

PROJECT_DTO_STATUS_VALUES: set[ProjectDtoStatus] = { 'CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING',  }

def check_project_dto_status(value: str) -> ProjectDtoStatus:
    if value in PROJECT_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_DTO_STATUS_VALUES!r}")
