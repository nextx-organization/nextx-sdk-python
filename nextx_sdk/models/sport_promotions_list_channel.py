from typing import Literal

SportPromotionsListChannel = Literal['Booking', 'None', 'Package', 'Retail']

SPORT_PROMOTIONS_LIST_CHANNEL_VALUES: set[SportPromotionsListChannel] = { 'Booking', 'None', 'Package', 'Retail',  }

def check_sport_promotions_list_channel(value: str) -> SportPromotionsListChannel:
    if value in SPORT_PROMOTIONS_LIST_CHANNEL_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SPORT_PROMOTIONS_LIST_CHANNEL_VALUES!r}")
