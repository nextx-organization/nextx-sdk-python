from typing import Literal

CreateOutletRequestTier = Literal['tier1', 'tier2', 'tier3']

CREATE_OUTLET_REQUEST_TIER_VALUES: set[CreateOutletRequestTier] = { 'tier1', 'tier2', 'tier3',  }

def check_create_outlet_request_tier(value: str) -> CreateOutletRequestTier:
    if value in CREATE_OUTLET_REQUEST_TIER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_OUTLET_REQUEST_TIER_VALUES!r}")
