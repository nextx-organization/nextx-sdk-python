from typing import Literal

PromotionRedemptionDtoSourceType = Literal['LineBookingOrder', 'PackageSubscription', 'ProShopOrder']

PROMOTION_REDEMPTION_DTO_SOURCE_TYPE_VALUES: set[PromotionRedemptionDtoSourceType] = { 'LineBookingOrder', 'PackageSubscription', 'ProShopOrder',  }

def check_promotion_redemption_dto_source_type(value: str) -> PromotionRedemptionDtoSourceType:
    if value in PROMOTION_REDEMPTION_DTO_SOURCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_REDEMPTION_DTO_SOURCE_TYPE_VALUES!r}")
