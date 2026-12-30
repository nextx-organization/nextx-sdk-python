from typing import Literal

CreateOutletRequestRank = Literal['standard', 'VIP']

CREATE_OUTLET_REQUEST_RANK_VALUES: set[CreateOutletRequestRank] = { 'standard', 'VIP',  }

def check_create_outlet_request_rank(value: str) -> CreateOutletRequestRank:
    if value in CREATE_OUTLET_REQUEST_RANK_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_OUTLET_REQUEST_RANK_VALUES!r}")
