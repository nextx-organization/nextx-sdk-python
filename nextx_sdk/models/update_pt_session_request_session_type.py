from typing import Literal

UpdatePtSessionRequestSessionType = Literal['GROUP', 'PERSONAL']

UPDATE_PT_SESSION_REQUEST_SESSION_TYPE_VALUES: set[UpdatePtSessionRequestSessionType] = { 'GROUP', 'PERSONAL',  }

def check_update_pt_session_request_session_type(value: str) -> UpdatePtSessionRequestSessionType:
    if value in UPDATE_PT_SESSION_REQUEST_SESSION_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_PT_SESSION_REQUEST_SESSION_TYPE_VALUES!r}")
