from typing import Literal

SubmitLeaveRequestLeaveType = Literal['FullDay', 'HalfDay']

SUBMIT_LEAVE_REQUEST_LEAVE_TYPE_VALUES: set[SubmitLeaveRequestLeaveType] = { 'FullDay', 'HalfDay',  }

def check_submit_leave_request_leave_type(value: str) -> SubmitLeaveRequestLeaveType:
    if value in SUBMIT_LEAVE_REQUEST_LEAVE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUBMIT_LEAVE_REQUEST_LEAVE_TYPE_VALUES!r}")
