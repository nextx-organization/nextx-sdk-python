from typing import Literal

PromotionLimitsDtoStackingMode = Literal['BestOnly', 'Stack']

PROMOTION_LIMITS_DTO_STACKING_MODE_VALUES: set[PromotionLimitsDtoStackingMode] = { 'BestOnly', 'Stack',  }

def check_promotion_limits_dto_stacking_mode(value: str) -> PromotionLimitsDtoStackingMode:
    if value in PROMOTION_LIMITS_DTO_STACKING_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_LIMITS_DTO_STACKING_MODE_VALUES!r}")
