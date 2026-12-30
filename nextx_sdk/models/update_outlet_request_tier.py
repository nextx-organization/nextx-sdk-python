from typing import Literal

UpdateOutletRequestTier = Literal['tier1', 'tier2', 'tier3']

UPDATE_OUTLET_REQUEST_TIER_VALUES: set[UpdateOutletRequestTier] = { 'tier1', 'tier2', 'tier3',  }

def check_update_outlet_request_tier(value: str) -> UpdateOutletRequestTier:
    if value in UPDATE_OUTLET_REQUEST_TIER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_OUTLET_REQUEST_TIER_VALUES!r}")
