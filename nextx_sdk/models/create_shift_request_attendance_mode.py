from typing import Literal

CreateShiftRequestAttendanceMode = Literal['FIXED', 'FLEXIBLE']

CREATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES: set[CreateShiftRequestAttendanceMode] = { 'FIXED', 'FLEXIBLE',  }

def check_create_shift_request_attendance_mode(value: str) -> CreateShiftRequestAttendanceMode:
    if value in CREATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES!r}")
