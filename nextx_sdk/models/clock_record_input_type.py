from typing import Literal

ClockRecordInputType = Literal['In', 'Out']

CLOCK_RECORD_INPUT_TYPE_VALUES: set[ClockRecordInputType] = { 'In', 'Out',  }

def check_clock_record_input_type(value: str) -> ClockRecordInputType:
    if value in CLOCK_RECORD_INPUT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CLOCK_RECORD_INPUT_TYPE_VALUES!r}")
