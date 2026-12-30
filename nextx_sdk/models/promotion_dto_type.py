from typing import Literal

PromotionDtoType = Literal['Audience', 'BonusHours', 'BulkHours', 'Combo', 'Coupon', 'OffPeak', 'OrderValue']

PROMOTION_DTO_TYPE_VALUES: set[PromotionDtoType] = { 'Audience', 'BonusHours', 'BulkHours', 'Combo', 'Coupon', 'OffPeak', 'OrderValue',  }

def check_promotion_dto_type(value: str) -> PromotionDtoType:
    if value in PROMOTION_DTO_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_DTO_TYPE_VALUES!r}")
