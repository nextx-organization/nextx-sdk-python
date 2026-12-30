from typing import Literal

ToolDtoStatus = Literal['MAINTENANCE', 'READY', 'RETIRED']

TOOL_DTO_STATUS_VALUES: set[ToolDtoStatus] = { 'MAINTENANCE', 'READY', 'RETIRED',  }

def check_tool_dto_status(value: str) -> ToolDtoStatus:
    if value in TOOL_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOL_DTO_STATUS_VALUES!r}")
