from typing import Literal

SportPromotionsListType = Literal['Audience', 'BonusHours', 'BulkHours', 'Combo', 'Coupon', 'OffPeak', 'OrderValue']

SPORT_PROMOTIONS_LIST_TYPE_VALUES: set[SportPromotionsListType] = { 'Audience', 'BonusHours', 'BulkHours', 'Combo', 'Coupon', 'OffPeak', 'OrderValue',  }

def check_sport_promotions_list_type(value: str) -> SportPromotionsListType:
    if value in SPORT_PROMOTIONS_LIST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SPORT_PROMOTIONS_LIST_TYPE_VALUES!r}")
