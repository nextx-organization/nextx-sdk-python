from typing import Literal

PromotionsRedemptionsListSourceType = Literal['LineBookingOrder', 'PackageSubscription', 'ProShopOrder']

PROMOTIONS_REDEMPTIONS_LIST_SOURCE_TYPE_VALUES: set[PromotionsRedemptionsListSourceType] = { 'LineBookingOrder', 'PackageSubscription', 'ProShopOrder',  }

def check_promotions_redemptions_list_source_type(value: str) -> PromotionsRedemptionsListSourceType:
    if value in PROMOTIONS_REDEMPTIONS_LIST_SOURCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTIONS_REDEMPTIONS_LIST_SOURCE_TYPE_VALUES!r}")
