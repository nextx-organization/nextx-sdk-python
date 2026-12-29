from typing import Literal

CommReportsChannelsListKind = Literal['Comment', 'Message']

COMM_REPORTS_CHANNELS_LIST_KIND_VALUES: set[CommReportsChannelsListKind] = { 'Comment', 'Message',  }

def check_comm_reports_channels_list_kind(value: str) -> CommReportsChannelsListKind:
    if value in COMM_REPORTS_CHANNELS_LIST_KIND_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {COMM_REPORTS_CHANNELS_LIST_KIND_VALUES!r}")
