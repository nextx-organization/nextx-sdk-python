from typing import Literal

ReasonItemRequestDowntime = Literal['BREAKDOWN', 'OTHER', 'PLANNED']

REASON_ITEM_REQUEST_DOWNTIME_VALUES: set[ReasonItemRequestDowntime] = { 'BREAKDOWN', 'OTHER', 'PLANNED',  }

def check_reason_item_request_downtime(value: str) -> ReasonItemRequestDowntime:
    if value in REASON_ITEM_REQUEST_DOWNTIME_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REASON_ITEM_REQUEST_DOWNTIME_VALUES!r}")
