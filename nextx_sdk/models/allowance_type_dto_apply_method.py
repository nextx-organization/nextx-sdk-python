from typing import Literal

AllowanceTypeDtoApplyMethod = Literal['FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS']

ALLOWANCE_TYPE_DTO_APPLY_METHOD_VALUES: set[AllowanceTypeDtoApplyMethod] = { 'FIXED_PER_PERIOD', 'PRO_RATED_BY_WORKDAYS',  }

def check_allowance_type_dto_apply_method(value: str) -> AllowanceTypeDtoApplyMethod:
    if value in ALLOWANCE_TYPE_DTO_APPLY_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ALLOWANCE_TYPE_DTO_APPLY_METHOD_VALUES!r}")
