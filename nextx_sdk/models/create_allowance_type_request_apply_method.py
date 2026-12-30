from typing import Literal

CreateAllowanceTypeRequestApplyMethod = Literal['FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS']

CREATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES: set[CreateAllowanceTypeRequestApplyMethod] = { 'FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS',  }

def check_create_allowance_type_request_apply_method(value: str) -> CreateAllowanceTypeRequestApplyMethod:
    if value in CREATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_ALLOWANCE_TYPE_REQUEST_APPLY_METHOD_VALUES!r}")
