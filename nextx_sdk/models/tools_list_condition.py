from typing import Literal

ToolsListCondition = Literal['IN_USE', 'LOW', 'MAINTENANCE', 'READY', 'RETIRED', 'WORN']

TOOLS_LIST_CONDITION_VALUES: set[ToolsListCondition] = { 'IN_USE', 'LOW', 'MAINTENANCE', 'READY', 'RETIRED', 'WORN',  }

def check_tools_list_condition(value: str) -> ToolsListCondition:
    if value in TOOLS_LIST_CONDITION_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOOLS_LIST_CONDITION_VALUES!r}")
