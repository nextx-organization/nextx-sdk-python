from typing import Literal

UpdateOutletRequestRank = Literal['standard', 'VIP']

UPDATE_OUTLET_REQUEST_RANK_VALUES: set[UpdateOutletRequestRank] = { 'standard', 'VIP',  }

def check_update_outlet_request_rank(value: str) -> UpdateOutletRequestRank:
    if value in UPDATE_OUTLET_REQUEST_RANK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_OUTLET_REQUEST_RANK_VALUES!r}")
