from typing import Literal

MemberAttendanceRequestAttendanceStatus = Literal['ATTENDED', 'NO_SHOW']

MEMBER_ATTENDANCE_REQUEST_ATTENDANCE_STATUS_VALUES: set[MemberAttendanceRequestAttendanceStatus] = { 'ATTENDED', 'NO_SHOW',  }

def check_member_attendance_request_attendance_status(value: str) -> MemberAttendanceRequestAttendanceStatus:
    if value in MEMBER_ATTENDANCE_REQUEST_ATTENDANCE_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEMBER_ATTENDANCE_REQUEST_ATTENDANCE_STATUS_VALUES!r}")
