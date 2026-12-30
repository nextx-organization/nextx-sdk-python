from typing import Literal

ReportsChannelsListKind = Literal['Comment', 'Message']

REPORTS_CHANNELS_LIST_KIND_VALUES: set[ReportsChannelsListKind] = { 'Comment', 'Message',  }

def check_reports_channels_list_kind(value: str) -> ReportsChannelsListKind:
    if value in REPORTS_CHANNELS_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {REPORTS_CHANNELS_LIST_KIND_VALUES!r}")
