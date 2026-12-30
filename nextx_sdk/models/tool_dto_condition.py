from typing import Literal

ToolDtoCondition = Literal['IN_USE', 'LOW', 'MAINTENANCE', 'READY', 'RETIRED', 'WORN']

TOOL_DTO_CONDITION_VALUES: set[ToolDtoCondition] = { 'IN_USE', 'LOW', 'MAINTENANCE', 'READY', 'RETIRED', 'WORN',  }

def check_tool_dto_condition(value: str) -> ToolDtoCondition:
    if value in TOOL_DTO_CONDITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOL_DTO_CONDITION_VALUES!r}")
