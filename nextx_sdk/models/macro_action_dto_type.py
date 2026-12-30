from typing import Literal

MacroActionDtoType = Literal['AddTag', 'Assign', 'RemoveTag', 'SendReply', 'SetStatus']

MACRO_ACTION_DTO_TYPE_VALUES: set[MacroActionDtoType] = { 'AddTag', 'Assign', 'RemoveTag', 'SendReply', 'SetStatus',  }

def check_macro_action_dto_type(value: str) -> MacroActionDtoType:
    if value in MACRO_ACTION_DTO_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MACRO_ACTION_DTO_TYPE_VALUES!r}")
