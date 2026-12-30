from typing import Literal

UpdateAllowanceTypeRequestApplyMethod = Literal['FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS']

UPDATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES: set[UpdateAllowanceTypeRequestApplyMethod] = { 'FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS',  }

def check_update_allowance_type_request_apply_method(value: str) -> UpdateAllowanceTypeRequestApplyMethod:
    if value in UPDATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES!r}")
