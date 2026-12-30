from typing import Literal

UpdatePtSessionStatusRequestNewStatus = Literal['CANCELLED', 'COMPLETED', 'NO_SHOW', 'SCHEDULED']

UPDATE_PT_SESSION_STATUS_REQUEST_NEW_STATUS_VALUES: set[UpdatePtSessionStatusRequestNewStatus] = { 'CANCELLED', 'COMPLETED', 'NO_SHOW', 'SCHEDULED',  }

def check_update_pt_session_status_request_new_status(value: str) -> UpdatePtSessionStatusRequestNewStatus:
    if value in UPDATE_PT_SESSION_STATUS_REQUEST_NEW_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_PT_SESSION_STATUS_REQUEST_NEW_STATUS_VALUES!r}")
