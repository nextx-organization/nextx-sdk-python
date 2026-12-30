from typing import Literal

ToolRequestLifeEndAction = Literal['MAINTENANCE', 'NONE', 'PURCHASE']

TOOL_REQUEST_LIFE_END_ACTION_VALUES: set[ToolRequestLifeEndAction] = { 'MAINTENANCE', 'NONE', 'PURCHASE',  }

def check_tool_request_life_end_action(value: str) -> ToolRequestLifeEndAction:
    if value in TOOL_REQUEST_LIFE_END_ACTION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOL_REQUEST_LIFE_END_ACTION_VALUES!r}")
