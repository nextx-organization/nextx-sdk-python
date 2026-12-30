from typing import Literal

ReasonItemRequestKind = Literal['DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT']

REASON_ITEM_REQUEST_KIND_VALUES: set[ReasonItemRequestKind] = { 'DOWNGRADE', 'DOWNTIME', 'PAUSE', 'REWORK', 'SCRAP', 'SPLIT',  }

def check_reason_item_request_kind(value: str) -> ReasonItemRequestKind:
    if value in REASON_ITEM_REQUEST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REASON_ITEM_REQUEST_KIND_VALUES!r}")
