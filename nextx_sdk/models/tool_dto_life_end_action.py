from typing import Literal

ToolDtoLifeEndAction = Literal['MAINTENANCE', 'NONE', 'PURCHASE']

TOOL_DTO_LIFE_END_ACTION_VALUES: set[ToolDtoLifeEndAction] = { 'MAINTENANCE', 'NONE', 'PURCHASE',  }

def check_tool_dto_life_end_action(value: str) -> ToolDtoLifeEndAction:
    if value in TOOL_DTO_LIFE_END_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOL_DTO_LIFE_END_ACTION_VALUES!r}")
