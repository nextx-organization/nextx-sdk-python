from typing import Literal

ShiftDtoAttendanceMode = Literal['FIXED', 'FLEXIBLE']

SHIFT_DTO_ATTENDANCE_MODE_VALUES: set[ShiftDtoAttendanceMode] = { 'FIXED', 'FLEXIBLE',  }

def check_shift_dto_attendance_mode(value: str) -> ShiftDtoAttendanceMode:
    if value in SHIFT_DTO_ATTENDANCE_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SHIFT_DTO_ATTENDANCE_MODE_VALUES!r}")
