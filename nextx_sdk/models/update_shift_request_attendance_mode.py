from typing import Literal

UpdateShiftRequestAttendanceMode = Literal['FIXED', 'FLEXIBLE']

UPDATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES: set[UpdateShiftRequestAttendanceMode] = { 'FIXED', 'FLEXIBLE',  }

def check_update_shift_request_attendance_mode(value: str) -> UpdateShiftRequestAttendanceMode:
    if value in UPDATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {UPDATE_SHIFT_REQUEST_ATTENDANCE_MODE_VALUES!r}")
