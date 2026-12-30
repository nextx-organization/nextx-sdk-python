from typing import Literal

OperationSpecConfirmMode = Literal['AUTO', 'MILESTONE', 'NONE', 'REQUIRED']

OPERATION_SPEC_CONFIRM_MODE_VALUES: set[OperationSpecConfirmMode] = { 'AUTO', 'MILESTONE', 'NONE', 'REQUIRED',  }

def check_operation_spec_confirm_mode(value: str) -> OperationSpecConfirmMode:
    if value in OPERATION_SPEC_CONFIRM_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {OPERATION_SPEC_CONFIRM_MODE_VALUES!r}")
