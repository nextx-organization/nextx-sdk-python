from typing import Literal

ProjectSummaryDtoStatus = Literal['CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING']

PROJECT_SUMMARY_DTO_STATUS_VALUES: set[ProjectSummaryDtoStatus] = { 'CANCELLED', 'COMPLETED', 'ON_HOLD', 'PLANNING', 'RUNNING',  }

def check_project_summary_dto_status(value: str) -> ProjectSummaryDtoStatus:
    if value in PROJECT_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROJECT_SUMMARY_DTO_STATUS_VALUES!r}")
