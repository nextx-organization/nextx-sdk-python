from typing import Literal

SportPromotionsListStatus = Literal['Active', 'Paused']

SPORT_PROMOTIONS_LIST_STATUS_VALUES: set[SportPromotionsListStatus] = { 'Active', 'Paused',  }

def check_sport_promotions_list_status(value: str) -> SportPromotionsListStatus:
    if value in SPORT_PROMOTIONS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SPORT_PROMOTIONS_LIST_STATUS_VALUES!r}")
